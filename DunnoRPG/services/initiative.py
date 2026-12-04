import re

from django.db.models import Count

from .. import models
from .character_effects import effect_stat_modifier


def perception_modifiers(characters):
    characters = list(characters)
    names = {character.name for character in characters}
    if not names:
        return {}
    modifiers = {character.pk: effect_stat_modifier(character, 'SPO') for character in characters}
    by_identity = {(character.owner, character.name): character.pk for character in characters}
    for modifier in models.Mods.objects.filter(character__in=names, field__iexact='SPO'):
        pk = by_identity.get((modifier.owner, modifier.character))
        if pk is not None:
            modifiers[pk] += modifier.value

    # Older equipment may name the GM as owner. Accept that only for unique character names.
    unique_names = {
        row['name'] for row in models.Character.objects.filter(name__in=names).values('name').annotate(
            count=Count('pk'),
        ) if row['count'] == 1
    }
    by_name = {character.name: character.pk for character in characters if character.name in unique_names}
    equipment = list(models.CharItems.objects.filter(character__in=names))
    descriptions = {}
    for description in models.Items.objects.filter(name__in={item.name for item in equipment}).order_by('pk'):
        descriptions.setdefault(description.name, description.skillStats or '')
    for item in equipment:
        pk = by_identity.get((item.owner, item.character), by_name.get(item.character))
        if pk is None:
            continue
        for token in descriptions.get(item.name, '').split(';'):
            match = re.fullmatch(r'SPO\s*([+-]\d+)', token.strip(), re.IGNORECASE)
            if match:
                modifiers[pk] += int(match[1])
    return modifiers


def current_initiative(character):
    return character.SPO + perception_modifiers([character])[character.pk]


def initiative_order(characters):
    characters = list(characters)
    modifiers = perception_modifiers(characters)
    rows = []
    for character in characters:
        frozen = character.inFight and character.fight_initiative is not None
        rows.append({
            'character': character,
            'score': character.fight_initiative if frozen else character.SPO + modifiers[character.pk],
            'frozen': frozen,
        })
    def priority(row):
        return -row['score'], (row['character'].type or '').casefold() != 'player'

    rows.sort(key=lambda row: (*priority(row), row['character'].name.casefold(), row['character'].pk))
    previous_priority = None
    for index, row in enumerate(rows, start=1):
        if priority(row) != previous_priority:
            rank = index
        row['rank'] = rank
        previous_priority = priority(row)
    return rows
