import re

from django.db import transaction
from django.db.models import OuterRef, Subquery

from .. import models


READ_BOOKS_EFFECT = 'Przeczytano książki'
HAND_INJURIES = {'Left': 'Uszkodzona lewa ręka', 'Right': 'Uszkodzona prawa ręka'}
LEG_INJURY = 'Uszkodzona noga'


def parse_amount(value):
    value = value.strip()
    if value.endswith("M"):
        return -abs(int(value[:-1]))
    return int(value)


@transaction.atomic
def add_active_effect(owner, character, name, time, desc='', refresh_time=None):
    effects = models.Effects.objects.filter(owner=owner, character=character)
    definitions = models.Effects_Decs.objects.order_by('pk')
    visited = set()
    while name not in visited:
        visited.add(name)
        definition = definitions.filter(name=name).first()
        actions = (definition.actions or '').split(';') if definition else []
        for action in actions:
            change = re.fullmatch(r'change([1-9][0-9]*)-(.+)', action.strip())
            if not change:
                continue
            target = change[2].strip()
            if target in visited or not definitions.filter(name=target).exists():
                continue
            # Serialize applications for a character before inspecting previous copies.
            models.Character.objects.select_for_update().filter(owner=owner, name=character).first()
            count = int(change[1])
            previous = list(effects.filter(name=name).order_by('pk')[:count - 1])
            if len(previous) + 1 < count:
                return models.Effects.objects.create(owner=owner, character=character, name=name, time=time, desc=desc)
            time = (int(time) + sum(effect.time for effect in previous) + count - 1) // count
            effects.filter(pk__in=[effect.pk for effect in previous]).delete()
            name = target
            refresh_time = None
            break
        else:
            if refresh_time is not None:
                existing = effects.filter(name=name).order_by('pk').first()
                if existing:
                    existing.time = refresh_time
                    existing.save(update_fields=['time'])
                    return existing
            return models.Effects.objects.create(owner=owner, character=character, name=name, time=time, desc=desc)


def _effect_definitions():
    return models.Effects_Decs.objects.filter(name=OuterRef('name')).order_by('pk')


def active_effects(character):
    if isinstance(character, dict):
        name, owner = character['name'], character.get('owner')
    else:
        name, owner = getattr(character, 'name', character), getattr(character, 'owner', None)
    effects = models.Effects.objects.filter(character=name)
    if owner is not None:
        effects = effects.filter(owner=owner)
    definitions = _effect_definitions()
    return effects.annotate(
        description=Subquery(definitions.values('desc')[:1]),
        actions=Subquery(definitions.values('actions')[:1]),
    ).order_by('pk')


def effect_actions(effects):
    for effect in effects:
        for index, action in enumerate((effect.actions or '').split(';')):
            yield effect, index, action.strip()


def injured_hands(character):
    return {
        action.removeprefix('disableHand-')
        for _, _, action in effect_actions(active_effects(character))
        if action in ('disableHand-Left', 'disableHand-Right')
    }


def injured_leg_count(character):
    return sum(action == 'injuredLeg' for _, _, action in effect_actions(active_effects(character)))


def dodge_disabled(character):
    return injured_leg_count(character) >= 2


def apply_body_hit_injury(character, part):
    name = None
    if part == 'hands':
        unusable = injured_hands(character)
        name = next((name for hand, name in HAND_INJURIES.items() if hand not in unusable), None)
    elif part == 'legs' and injured_leg_count(character) < 2:
        name = LEG_INJURY

    if name:
        add_active_effect(character.owner, character.name, name, 1000)
    return name


def mobility_penalty(character):
    penalty = 0
    for _, _, action in effect_actions(active_effects(character)):
        match = re.fullmatch(r'mobility-(?:M([0-9]+)|([0-9]+)M)', action, re.IGNORECASE)
        if match:
            penalty += int(match[1] or match[2])
    return penalty


def mobility_percent_modifier(character):
    modifier = -sum(
        int(match[1]) for _, _, action in effect_actions(active_effects(character))
        if (match := re.fullmatch(r'mobility-([0-9]+)pcM', action, re.IGNORECASE))
    )
    return modifier - (50 if injured_leg_count(character) == 1 else 0)


def mobility_cap(character):
    caps = [
        int(match[1]) for _, _, action in effect_actions(active_effects(character))
        if (match := re.fullmatch(r'mobility-max([0-9]+)', action, re.IGNORECASE))
    ]
    if dodge_disabled(character):
        caps.append(1)
    return min(caps, default=None)


def _stat_modifier(effects, field):
    pattern = rf'{re.escape(field)}([+-][0-9]+)'
    return sum(
        int(match[1]) for _, _, action in effect_actions(effects)
        if (match := re.fullmatch(pattern, action, re.IGNORECASE))
    )


def effect_stat_modifier(character, field):
    return _stat_modifier(active_effects(character), field)


def effect_stat_modifiers(characters, field):
    identities = {char.pk: (char.owner, char.name) for char in characters}
    by_character = {identity: [] for identity in identities.values()}
    effects = models.Effects.objects.filter(
        character__in={name for _, name in by_character},
        owner__in={owner for owner, _ in by_character},
    ).annotate(actions=Subquery(_effect_definitions().values('actions')[:1])).only('owner', 'character')
    for effect in effects:
        key = (effect.owner, effect.character)
        if key in by_character:
            by_character[key].append(effect)
    return {pk: _stat_modifier(by_character[key], field) for pk, key in identities.items()}


def adrenaline_percent(character):
    return min(100, sum(
        int(match[1]) for _, _, action in effect_actions(active_effects(character))
        if (match := re.fullmatch(r'adrenaline-([0-9]+)', action, re.IGNORECASE))
    ))


def disadvantage_dice(character, dodge=False):
    # Keep the old action token compatible, but roll two K6 instead of K12.
    sides = {'disadvantageAll': [6], 'disadvantageAll-K12': [6, 6], 'disadvantageAll-2K6': [6, 6]}
    dice = [
        die
        for _, _, action in effect_actions(active_effects(character))
        if action in sides
        for die in sides[action]
    ]
    if dodge and injured_leg_count(character) == 1:
        dice.append(6)
    return dice


def advantage_dice(character):
    sides = {'advantageAll': [6], 'advantageAll-K12': [6, 6], 'advantageAll-2K6': [6, 6]}
    return [
        die
        for _, _, action in effect_actions(active_effects(character))
        if action in sides
        for die in sides[action]
    ]


def balance_roll_valid(used, roll):
    if not used:
        return True
    try:
        return abs(used) <= int(roll) <= 6 * abs(used)
    except (TypeError, ValueError):
        return False


def round_effects(effects):
    rolls = []
    actions_left = []
    hp_changes = []
    mobility_modifier = 0
    for effect, index, action in effect_actions(effects):
        damage = re.fullmatch(r'damageAll(\|ignoreArmor)?-K([1-9][0-9]*)', action)
        action_count = re.fullmatch(r'action-([0-9]+)', action)
        hp_change = re.fullmatch(r'addHP-([+-]?[0-9]+M?)', action)
        mobility = re.fullmatch(r'mobility-([0-9]+)pc', action, re.IGNORECASE)
        mobility_penalty = re.fullmatch(r'mobility\|endRound-([0-9]+)pcM', action, re.IGNORECASE)
        if damage:
            rolls.append({
                'field': f'effect_roll_{effect.pk}_{index}',
                'name': effect.name,
                'sides': int(damage[2]),
                'ignore_armor': bool(damage[1]),
            })
        elif action_count:
            actions_left.append(int(action_count[1]))
        elif hp_change:
            hp_changes.append(parse_amount(hp_change[1]))
        elif mobility:
            mobility_modifier += int(mobility[1])
        elif mobility_penalty:
            mobility_modifier -= int(mobility_penalty[1])
        elif action.lower() == 'mobility-100':
            mobility_modifier += 100
    return rolls, min(actions_left) if actions_left else 1, hp_changes, mobility_modifier
