from django import template
from django.template.defaultfilters import linebreaksbr
from django.template.loader import render_to_string
from django.db import DatabaseError
from django.templatetags.static import static
from django.utils.safestring import mark_safe
from django.utils.text import Truncator
from DunnoRPG import models
from DunnoRPG.services.armor import armor_by_durability
from DunnoRPG.services.initiative import perception_modifiers
from DunnoRPG.services.character_effects import (
    READ_BOOKS_EFFECT, active_effects, advantage_dice, disadvantage_dice, dodge_disabled, effect_stat_modifier,
    injured_hands, mobility_cap, mobility_penalty, mobility_percent_modifier,
)
from django.apps import apps
from django.shortcuts import get_object_or_404
from html import escape
import math
import json
from pathlib import Path
from threading import Lock
import re
import traceback

register = template.Library()

CHAPTER_BACKGROUNDS = 'DunnoRPG/img/bg'
CHAPTER_BACKGROUNDS_DIR = Path(__file__).resolve().parents[1] / 'static' / CHAPTER_BACKGROUNDS
_stylesheet_lock = Lock()


@register.simple_tag
def game_stylesheet():
    # On a cold cache, simultaneous compilations can overwrite the same CSS file.
    with _stylesheet_lock:
        return render_to_string('dunnorpg/game_stylesheet.html')


@register.simple_tag
def chapter_background_url(chapter=None):
    from DunnoRPG.views import CHAPTER_NAME_ALIASES, get_current_chapter

    try:
        chapter = chapter or get_current_chapter()
        chapter = CHAPTER_NAME_ALIASES.get(chapter, chapter)
        background_name = f'{chapter}_background'.casefold()
        for asset in CHAPTER_BACKGROUNDS_DIR.iterdir():
            if asset.stem.casefold() == background_name and asset.is_file():
                return static(f'{CHAPTER_BACKGROUNDS}/{asset.name}')
    except (DatabaseError, OSError, ValueError):
        return ''
    return ''


@register.filter
def resource_entries(value):
    entries = []
    for entry in (value or '').split('|'):
        entry = entry.strip()
        if not entry:
            continue
        description, separator, amount = entry.rpartition('-')
        if separator and description.strip() and amount.strip().isdigit():
            entries.append({'description': description.strip(), 'amount': int(amount.strip())})
        else:
            entries.append({'description': entry, 'amount': None})
    return entries

@register.filter
def as_percentage(value):
    try:
        percentage = float(value) * 100
        return f"{percentage:g}%"
    except (TypeError, ValueError):
        return "-"

#OBJECT-GET
@register.filter
def getObjectName(model, object_id):
    for listed_model in apps.get_models():
        if listed_model.__name__ == model:
            try:
                return listed_model.objects.filter(id=object_id).first().name
            except:
                return listed_model.objects.filter(id=object_id).first()
    return None

#ITEM-GET
@register.filter
def getItemStatByName(itemName):
    if hasattr(itemName, "item_stat"):
        return itemName.item_stat
    try:
        item = models.Items.objects.all().filter(name=itemName).values()[0]
        if item['type'].lower() != 'shield':
            return f"{item['dmgDice']}, {item['AP']}% AP"
        else:
            return f"Blok: {item['block']}"
    except:
        pass

@register.filter
def getItemStatByDurability(itemName, currentDurability):
    try:
        item = models.Items.objects.all().filter(name=itemName).values()[0]
        if item['type'].lower() != 'shield':
            return f"{item['dmgDice']}, {item['AP']}% AP"

        durability_block = math.ceil(int(currentDurability) / 50)
        return f"Blok: {min(item['block'], durability_block)}"
    except:
        pass
    
@register.filter
def getItemAP(itemName, charId=0):
    print(charId)
    item = get_object_or_404(models.Items, name=itemName)
    if charId != 0:
        char = get_object_or_404(models.Character, id=charId)
        if item.dualHanded and char.chosen_class.lower()=='barbarzyńca: droga rosomaka':
            return item.AP//2
    return item.AP

@register.filter
def getItemArmor(itemName, charId=0):
    char_name = ''
    if charId != 0:
        char = get_object_or_404(models.Character, id=charId)
        char_name = char.name
    normal_armor = get_object_or_404(models.Items, name=itemName).armor

    if char_name=='':
        item = models.CharItems.objects.filter(name=itemName).first()
    else:
        item = models.CharItems.objects.filter(name=itemName, character=char_name).first()

    try:
        armor_from_durability = armor_by_durability(normal_armor, item.durability)
    except:
        armor_from_durability = normal_armor
    
    if normal_armor != 0:
        return armor_from_durability
    else:
        return normal_armor
    #return get_object_or_404(models.Items, name=itemName).armor - OLD

@register.filter
def getItemArmorByDurability(itemName, currentDurability):
    item = get_object_or_404(models.Items, name=itemName)
    if item.armor == 0:
        return 0

    try:
        return armor_by_durability(item.armor, currentDurability)
    except:
        return item.armor

@register.filter
def getItemWeight(itemName):
    return get_object_or_404(models.Items, name=itemName).weight

@register.filter
def getItemDamageType(itemName):
    damage_type = (get_object_or_404(models.Items, name=itemName).dmg_type or "").strip()
    return "" if damage_type in {"None", "-"} else damage_type

@register.filter
def getItemUseInfo(itemName):
    if hasattr(itemName, "use_info"):
        return itemName.use_info
    return get_object_or_404(models.Items, name=itemName).use_info or ""

@register.filter
def getItemExtraCapacity(itemName):
    return get_object_or_404(models.Items, name=itemName).extra_capacity

@register.filter
def getArmorWeightType(itemName):
    if hasattr(itemName, "armor_weight_label"):
        return itemName.armor_weight_label
    armor_weight_labels = {
        "light": "Lekkie",
        "light+": "Lekkie+",
        "medium": "Średnie",
        "medium+": "Średnie+",
        "heavy": "Ciężkie",
    }

    types = { #first index for light armor, second for medium and above is heavy armor
    "Helmet": [1.5, 2.5],
    "Torso": [4,7],
    "Boots": [0.5, 1.1],
    "Gloves": [1, 2],
    "Amulet": [1, 2]
    }

    weightType = ""
    item = get_object_or_404(models.Items, name=itemName)
    weight = item.weight
    type = item.type
    armor_weight = (item.armor_weight or "").strip().lower()

    if armor_weight in armor_weight_labels:
        return armor_weight_labels[armor_weight]

    if type not in types:
        return "Broń"

    if weight < types[type][0]:
        weightType = "Lekkie"
    elif weight < types[type][1]:
        weightType = "Średnie"
    else:
        weightType = "Ciężkie"

    return weightType

@register.filter
def getItemBonus(itemName):
    bonus = 0 #get_object_or_404(models.Items, name=itemName).diceBonus
    if bonus>=0:
        return f"+{bonus}"
    else:
        return bonus

@register.filter
def getItemBlock(itemName):
    return get_object_or_404(models.Items, name=itemName).block

@register.filter
def getMaxDurability(itemName):
    try:
        return get_object_or_404(models.Items, name=itemName).maxDurability 
    except:
        return "?"

@register.filter
def getStaffMagicDmg(itemName, charId):

    if charId==0:
        intelligence = 0
    else:
        char = get_object_or_404(models.Character, id=charId)
        intelligence = char.INT

    item = get_object_or_404(models.Items, name=itemName)
    rarity = (item.rarity or "").strip().lower()

    if item.type=="Wand":
        dictionary_dmg = {
            "start-weapon": -7,
            "neutral-low": -7,
            "neutral-high": -6,
            "unique": -5,
            "magical": -4,
            "uncommon": -3,
            "legendary": -2,
        }
        dictionary_ap = {
            "start-weapon": 0,
            "neutral-low": 0,
            "neutral-high": 1,
            "unique": 2,
            "magical": 3,
            "uncommon": 4,
            "legendary": 5,
        }

        dmg = dictionary_dmg.get(rarity, dictionary_dmg["neutral-low"])+intelligence
        if dmg > 0:
            dmg = f"+{dmg}"

        return f"[1K{dmg}, {dictionary_ap.get(rarity, dictionary_ap['neutral-low'])}% AP]"
    else:
        return ""

    #return dmg based on type and character int 


ITEM_TYPE_TRANSLATIONS_PL = {
    "amulet": "Amulet",
    "animal": "Zwierzę",
    "axe": "Topór",
    "boots": "Buty",
    "bow": "Łuk",
    "crossbow": "Kusza",
    "dagger": "Sztylet",
    "gloves": "Rękawice",
    "halberd": "Halabarda",
    "hammer": "Młot",
    "helmet": "Hełm",
    "knuckles": "Kastet",
    "longbow": "Długi łuk",
    "lute": "Lutnia",
    "mace": "Buzdygan",
    "mount armor": "Pancerz wierzchowca",
    "musket": "Muszkiet",
    "other": "Inne",
    "pickaxe": "Kilof",
    "pistol": "Pistolet",
    "saber": "Szabla",
    "shield": "Tarcza",
    "shortbow": "Krótki łuk",
    "singlehand": "Jednoręczne",
    "spear": "Włócznia",
    "staff": "Laska",
    "sword": "Miecz",
    "torso": "Napierśnik",
    "wand": "Kostur",
}

def translate_item_type_pl(item_type):
    key = (item_type or "").strip().lower()
    return ITEM_TYPE_TRANSLATIONS_PL.get(key, item_type)

@register.filter
def getItemType(itemName, translate="none"):
    
    translations_pl = {
        "Sword": "Miecz",
        "Axe": "Topór",
        "Dagger": "Sztylet",
        "Wand": "Kostur",
        "shield": "Tarcza",
        "Pistol": "Pistolet",
        "Hammer": "Młot",
        "SingleHand": "Jednoręczne",
        "Mace": "Buzdygan",
        "Spear": "Włócznia",
        "knuckles": "kastet",
        "Saber": "Szabla",
        "Shield": "Tarcza",
        "Halberd": "Halabarda",
        "Crossbow": "Kusza",
        "Staff": "Laska",
        "Musket": "Muszkiet",
        "Lute": "Lutnia",
        "Bow": "Łuk",
        "Helmet": "Hełm",
        "Torso": "Napierśnik",
        "Boots": "Buty",
        "Gloves": "Karwasze"
    }

    type = itemName.item_type if hasattr(itemName, "item_type") else get_object_or_404(models.Items, name=itemName).type
    if translate=="none":
        return type
    elif translate=="pl":
        return translate_item_type_pl(type)

@register.filter
def itemTypePl(item_type):
    translations_pl = {
        "Helmet": "Hełm",
        "Torso": "Napierśnik",
        "Gloves": "Rękawice",
        "Boots": "Buty",
        "Shield": "Tarcza",
        "shield": "Tarcza",
        "Pistol": "Pistolet",
        "Dagger": "Sztylet",
        "Sword": "Miecz",
    }
    return translate_item_type_pl(item_type)

@register.filter
def armorWeightPlPlural(armor_weight):
    translations_pl = {
        "light": "Lekkie",
        "light+": "Lekkie+",
        "medium": "Średnie",
        "medium+": "Średnie+",
        "heavy": "Ciężkie",
    }
    key = (armor_weight or "").strip().lower()
    return translations_pl.get(key, armor_weight)

@register.filter
def ammoTypePl(ammo_type):
    translations_pl = {
        "bullet": "Kule",
        "arrow": "Strzały",
        "cannon_ball": "Kula armatnia",
        "bolt": "Bełty",
    }
    key = (ammo_type or "").strip().lower()
    return translations_pl.get(key, ammo_type)

@register.filter
def getItemRarity(itemName):
    if hasattr(itemName, "rarity"):
        return itemName.rarity
    try:
        return models.Items.objects.filter(name=itemName).get().rarity
    except:
        return None
    
@register.filter
def getItemPrice(itemName, full=False):
    try:
        price = models.Items.objects.filter(name=itemName).get().price
        if full:
            rawPriceFull = price*2
            priceFull = "{:.1f}".format(rawPriceFull) # e.g. 10.1
            return priceFull
        else: return price
    except:
        return None
    
@register.filter
def getSkill(itemName):
    try:
        return models.Items.objects.filter(name=itemName).get().skill
    except:
        return False

@register.filter
def getVisibleSkill(itemName, user):
    try:
        item = models.Items.objects.filter(name=itemName).get()
        skill = item.skill or ""
        hidden_skill = item.hiddenSkill or ""

        if getattr(user, "is_superuser", False) and hidden_skill:
            if skill:
                return f"{skill} | {hidden_skill}"
            return hidden_skill
        return skill
    except:
        return False

@register.filter
def getSkillAndDesc(itemName):
    try:
        limit = 80
        row = models.Items.objects.filter(name=itemName).get()
        skill = row.skill
        desc = row.desc

        if not skill or skill == "":
            full = desc
        else:
            full = f"{skill} | {desc}"

        if len(full)>limit:
            return full[:limit]+"..."
        return full

    except Exception as e:
        print(e)
        return False

@register.filter
def getVisibleSkillAndDesc(itemName, user):
    if hasattr(itemName, "visible_description"):
        return itemName.visible_description
    try:
        limit = 80
        row = models.Items.objects.filter(name=itemName).get()
        skill = getVisibleSkill(itemName, user)
        desc = row.desc

        if not skill:
            full = desc
        else:
            full = f"{skill} | {desc}"

        if len(full)>limit:
            return full[:limit]+"..."
        return full

    except Exception as e:
        print(e)
        return False

@register.filter
def getDescId(itemName):
    if hasattr(itemName, "item_id"):
        return itemName.item_id
    try:
        return models.Items.objects.filter(name=itemName).values()[0]['id']
    except:
        return ''
   
@register.filter
def getItemDesc(itemName):
    try:
        limit = 80
        full_desc = models.Items.objects.filter(name=itemName).values()[0]['desc']
        if len(full_desc)>limit:
            return full_desc[:limit]+"..."
        return full_desc
    except:
        return ''

   
#ITEM-IS
@register.filter
def isDualHanded(itemName):
    try:
        return models.Items.objects.all().filter(name=itemName).values()[0]['dualHanded']
    except:
        pass    

@register.filter
def isShield(itemName):
    try:
        if models.Items.objects.all().filter(name=itemName).values()[0]['type'].lower() == 'shield':
            return True
        else:
            return False
    except:
        return False
    
@register.filter
def isArmor(itemName):
    try:
        armor = ['helmet','armor','torso','boots','gloves','amulet', 'mount armor']
        if models.Items.objects.all().filter(name=itemName).values()[0]['type'].lower() in armor:
            return True
        else:
            return False
    except:
        return False    
    
@register.filter
def isPreffereOrUnliked(character, itemName):
    if len(itemName)>0:
        try:
            weapon_type = models.Items.objects.all().filter(name=itemName).values()[0]['type'].lower()
            character_bonus = models.Character.objects.all().filter(name=character).values()[0]['weaponBonus']
            charater_preffered = models.Character.objects.all().filter(name=character).values()[0]['preferredWeapons'].split(';')
            
            if weapon_type in charater_preffered:
                return f"(+{character_bonus})"
            else:
                return ""
        except:
            return ""
    else:
        return ""


def has_military_training(character):
    return models.Skills.objects.filter(
        character=character.name,
        skill__iexact="wojskowe przeszkolenie",
    ).exists()


def filter_item_effective_range(item):
    if item.range != 0:
        return item.range

    item_type = (item.type or "").lower()
    if item_type in ["halberd", "spear", "glaive", "trident", "broń drzewcowa"]:
        return 3 if item.dualHanded else 2
    return 2 if item.dualHanded else 1


def is_military_training_polearm(item):
    return (
        item.dualHanded
        and (item.category or "").lower() == "weapon_melee"
        and filter_item_effective_range(item) == 3
    )


@register.filter
def handNotAllowed(character, hand): #To be extended of handling classes, skills and exceptions
    char = get_object_or_404(models.Character, name=character)
    chosen_hand = hand.capitalize()
    if hand.lower()=='left':
        try:
            rightItem = models.CharItems.objects.filter(character=char.name, hand="Right").first()
            rightItemDesc = get_object_or_404(models.Items, name=rightItem.name)
        except:
            return False
        
        if rightItemDesc.dualHanded:
            if has_military_training(char) and is_military_training_polearm(rightItemDesc):
                return False
            return True
        return False    
    elif hand.lower()=='right':
        try:
            leftItem = models.CharItems.objects.filter(character=char.name, hand="Left").first()
            leftItemDesc = get_object_or_404(models.Items, name=leftItem.name)
        except:
            return False
        
        if leftItemDesc.dualHanded:
            if has_military_training(char) and is_military_training_polearm(leftItemDesc):
                return False
            return True
        return False   
        


@register.filter
def rightItemNotAllowed(character):
    char = get_object_or_404(models.Character, name=character)
    skills = models.Skills.objects.filter(character=char.name)

    try:
        leftItem = models.CharItems.objects.filter(character=char.name, hand="Left").first()
        leftItemDesc = get_object_or_404(models.Items, name=leftItem.name)
    except:
        return False

    allowing_skills = {
        "wojskowe przeszkolenie": ["spear", "halberd", "glaive"]
    }

    for skill in skills:
        if skill.skill.lower() in allowing_skills.keys():
            print(leftItemDesc.type.lower(), allowing_skills[skill.skill.lower()])
            if leftItemDesc.type.lower() not in allowing_skills[skill.skill.lower()]:
                return True
            return False
    
    if not leftItemDesc.dualHanded:
        return False
    
    return True

stats_path = Path(__file__).resolve().parent.parent / 'json_data' / 'definitions.json'
with stats_path.open(encoding='utf-8') as stats_file:
    definitions = json.load(stats_file)
@register.filter
def textWithDefinition(text):

    parts = []
    for chunk in re.split(r'(\s+)', str(text)):
        if not chunk or chunk.isspace():
            parts.append(chunk)
            continue

        match = re.match(r'^\|\|([^\s.,;:!?()[\]{}"\']+)(.*)$', chunk)
        if not match:
            parts.append(escape(chunk))
            continue

        term, suffix = match.groups()
        definition = definitions.get(term, '')
        parts.append(
            f'<span onclick=\'showInfoCard("{term}",{json.dumps(definition, ensure_ascii=False)})\' '
            f'style="cursor:pointer;" class="text-decoration-underline">{escape(term)}</span>{escape(suffix)}'
        )

    txtFixed = f'<li class="h5 list-group-item bg-dark text-warning">{"".join(parts)}</li>'
    return mark_safe(txtFixed)

@register.filter
def textWithDefinitionStandard(text):

    parts = []
    for chunk in re.split(r'(\s+)', str(text)):
        if not chunk or chunk.isspace():
            parts.append(chunk)
            continue

        match = re.match(r'^\|\|([^\s.,;:!?()[\]{}"\']+)(.*)$', chunk)
        if not match:
            parts.append(escape(chunk))
            continue

        term, suffix = match.groups()
        definition = definitions.get(term, '')
        parts.append(
            f'<span onclick=\'showInfoCard("{term}",{json.dumps(definition, ensure_ascii=False)})\' '
            f'style="cursor:pointer;" class="text-decoration-underline">{escape(term)}</span>{escape(suffix)}'
        )

    return mark_safe("".join(parts))

def _text_with_definition_html(text):
    if '||' not in text:
        return escape(text)
    parts = []
    for chunk in re.split(r'(\s+)', str(text)):
        if not chunk or chunk.isspace():
            parts.append(chunk)
            continue

        match = re.match(r'^\|\|([^\s.,;:!?()[\]{}"\']+)(.*)$', chunk)
        if not match:
            parts.append(escape(chunk))
            continue

        term, suffix = match.groups()
        definition = definitions.get(term, '')
        parts.append(
            f'<span onclick=\'showInfoCard("{term}",{json.dumps(definition, ensure_ascii=False)})\' '
            f'style="cursor:pointer;" class="text-decoration-underline">{escape(term)}</span>{escape(suffix)}'
        )

    return "".join(parts)

@register.filter
def citySkillPreview(text, skill_ids):
    return itemSkillWithLinks(text, max_length=100, skill_ids=skill_ids)


@register.filter
def itemSkillWithLinks(text, max_length=None, skill_ids=None):
    rendered = []
    raw_text = str(text or "")
    cursor = 0

    for match in re.finditer(r'\|\|\|(.+?)\|\|\|', raw_text):
        rendered.append(_text_with_definition_html(raw_text[cursor:match.start()]))

        skill_name = match.group(1).strip()
        if skill_ids is None:
            skill_id = models.Skills_Decs.objects.filter(name__iexact=skill_name).values_list('pk', flat=True).first()
        else:
            skill_id = skill_ids.get(skill_name.casefold())
        if skill_id is not None:
            rendered.append(
                f'<span class="text-info text-decoration-underline" style="cursor:pointer;" '
                f'onclick="showIframe(\'/dunnorpg/skills/{skill_id}\')">{escape(skill_name)}</span>'
            )
        else:
            rendered.append(escape(skill_name))

        cursor = match.end()

    rendered.append(_text_with_definition_html(raw_text[cursor:]))
    html = "".join(rendered)
    if max_length is None:
        return linebreaksbr(mark_safe(html))
    if len(html) > int(max_length):
        preview = Truncator(html).chars(int(max_length), truncate="", html=True)
        if preview != html:
            html = preview + "..."
    return mark_safe(html)

@register.filter
def beautifySplit(text, splitBy):
    text = text.replace("all", "Wszyscy")

    return text.replace(splitBy, ', ')

@register.filter
def classUrlsJson(text):
    urls = {}
    for class_name in str(text or "").split(";"):
        class_name = class_name.strip()
        if not class_name or class_name.lower() == "all":
            continue

        class_obj = models.Classes.objects.filter(name=class_name).first()
        if class_obj:
            urls[class_name] = f"/dunnorpg/info/classes/{class_obj.id}"

    return mark_safe(json.dumps(urls, ensure_ascii=False))

@register.filter
def classSkillHref(text):
    try:
        if "-" in text:
            parts = text.split('-')
            lvl = parts.pop()
            skill_name = "-".join(parts)
        else:
            skill_name = text

        skill = models.get_object_or_404(models.Skills_Decs, name=skill_name)

        return f"/dunnorpg/skills/{skill.id}"
    except:
        return ""

@register.filter
def beautifyClassFreeSkill(text):
    if text=="":
        return "Brak"

    parts = text.split('-')
    lvl = parts.pop()
    skill_name = "-".join(parts)

    return f"{skill_name} lvl. {lvl}"

@register.filter
def beautifyClassHpMod(text):
    change = int(text)
    if change>0:
        return f"+{change}"
    return change

#CHARACTER-GET
@register.filter
def getMod(character,stat_for_mod):
    if stat_for_mod == 'SPO':
        char = models.Character.objects.get(pk=character['id'])
        return f'{perception_modifiers([char])[char.pk]:+d}'
    value = effect_stat_modifier(character, stat_for_mod)
    for stat in models.Mods.objects.all().filter(character=character['name'], field=stat_for_mod).values():
        value += stat['value']
    items = []
    for item in models.CharItems.objects.all().filter(character=character['name']):
        try:
            stats = models.Items.objects.all().filter(name=item.name).first().skillStats.split(';')
            for stat in stats:
                if stat[:-2].lower() == stat_for_mod.lower():
                    if stat[-2] == "+":
                        value += int(stat[-1])
                    elif stat[-2] == "-":
                        value -= int(stat[-1])
        except:
            pass
    if value>=0:
        value = f"+{value}"
    return value

@register.filter
def getModFromId(charId,stat_for_mod):
    character = get_object_or_404(models.Character, id=charId)
    if stat_for_mod == 'SPO':
        return f'{perception_modifiers([character])[character.pk]:+d}'
    value = effect_stat_modifier(character, stat_for_mod)
    for stat in models.Mods.objects.all().filter(character=character.name, field=stat_for_mod).values():
        value += stat['value']
    items = []
    for item in models.CharItems.objects.all().filter(character=character.name):
        try:
            stats = models.Items.objects.all().filter(name=item.name).first().skillStats.split(';')
            for stat in stats:
                if stat[:-2].lower() == stat_for_mod.lower():
                    if stat[-2] == "+":
                        value += int(stat[-1])
                    elif stat[-2] == "-":
                        value -= int(stat[-1])
        except:
            pass
    if value>=0:
        value = f"+{value}"
    return value

@register.filter
def getMobilityMod(character):
    mobility_fields = ["mobility", "Mobility", "MOB", "mob", "Mob"]
    value = 0
    if isinstance(character, dict):
        character_name = character.get('name')
        race_name = character.get('race')
    else:
        character_name = getattr(character, 'name', character)
        race_name = getattr(character, 'race', None)
    race = models.Races.objects.filter(name=race_name).first()
    if race:
        value += race.mobilityChange
    for mod in models.Mods.objects.filter(character=character_name, field__in=mobility_fields).values():
        value += mod['value']
    value -= mobility_penalty(character)
    if value >= 0:
        return f"+{value}"
    return value

@register.filter
def is_read_books_effect(name):
    return name == READ_BOOKS_EFFECT


@register.filter
def getCharacterEffects(character):
    return sorted(active_effects(character), key=lambda effect: is_read_books_effect(effect.name))


@register.simple_tag
def character_mutations(character):
    names = list(dict.fromkeys(character.mutation_names))
    descriptions = dict(
        models.Mutations.objects.filter(name__in=names).order_by('-pk').values_list('name', 'description')
    )
    return [{'name': name, 'description': descriptions.get(name)} for name in names]


register.filter('effectDisadvantageDice', disadvantage_dice)
register.filter('effectAdvantageDice', advantage_dice)
register.filter('dodgeDisabled', dodge_disabled)
register.filter('injuredHands', injured_hands)
register.filter('mobilityPercentModifier', mobility_percent_modifier)
register.filter('mobilityCap', mobility_cap)

@register.filter
def getCharacterEffectsCount(character):
    return active_effects(character).count()

@register.filter
def getEffectDesc(effect):
    return models.Effects_Decs.objects.all().filter(name=effect).values()[0]['desc']

@register.filter
def getEffectsBonus(character_name, action):
    #WORK IN PROGRESS
    #TODO: Most likely to be deleted as effects will be more informative then real values: advantage/disadvantage/information
    """
    if action=='accuraccy':
        categories = ['cel','all']
    elif action=='attack':
        categories = ['all','attack','attack&parry']
    elif action=='parry':
        categories = ['all','parry','attack&parry']
    elif action=='dodge':
        categories = ['all','dodge']
    
    
    acc_effects = []
    bonus = 0

    for effect in models.Effects_Decs.objects.all().values():
        if effect['category'] in categories:
            acc_effects.append(effect['name'])
    
    for effect in models.Effects.objects.all().filter(character=character_name).values():
        if effect['name'] in acc_effects:
            bonus += effect['bonus']

    return bonus
    """
    return 0

@register.filter
def getAmuletAttackBonus(charName):
    try:
        amulet = models.Items.objects.filter(
            name=models.CharItems.objects.filter(character=charName, position='Amulet').first().name
            ).first()
        return amulet.dmgDice
    except:
        return 0
    
@register.filter
def getDurabilityPercent(itemName, currentDurability):
    maxDur = getMaxDurability(itemName)
    raw_perc = float(currentDurability)/float(maxDur)
    perc = format(raw_perc, '.0%')
    return f"({perc})"

@register.filter
def getArmor(charName):
    char = get_object_or_404(models.Character, name=charName)
    helmet = models.CharItems.objects.filter(character=charName, position='Helmet').first()
    torso = models.CharItems.objects.filter(character=charName, position='Torso').first()
    boots = models.CharItems.objects.filter(character=charName, position='Boots').first()
    gloves = models.CharItems.objects.filter(character=charName, position='Gloves').first()
    amulets = models.CharItems.objects.filter(character=charName, position='Amulet').first()
    items = [helmet,torso,boots,gloves,amulets]
    
    armor = 0
    
    for item in items:
        try:
            desc_armor = models.Items.objects.filter(name=item.name).first().armor
            if desc_armor != 0:
                armor += armor_by_durability(desc_armor, item.durability)
            #armor += models.Items.objects.filter(name=item.name).first().armor - OLD
        except:
            pass
    
    return armor

@register.filter
def getBeltWeight(charName):
    weight = 0
    for equipped in models.CharItems.objects.filter(character=charName, hand__in=("Side", "Side2")):
        item = models.Items.objects.filter(name=equipped.name).first()
        if item:
            weight += item.weight
    return weight


@register.filter
def getArmorWeight(charName):
    char = get_object_or_404(models.Character, name=charName)
    helmet = models.CharItems.objects.filter(character=charName, position='Helmet').first()
    torso = models.CharItems.objects.filter(character=charName, position='Torso').first()
    boots = models.CharItems.objects.filter(character=charName, position='Boots').first()
    gloves = models.CharItems.objects.filter(character=charName, position='Gloves').first()
    amulets = models.CharItems.objects.filter(character=charName, position='Amulet').first()
    items = [helmet,torso,boots,gloves,amulets]
    
    weight = 0

    types = { #first index for light armor, second for medium and above is heavy armor
    "helmet": [1.5, 2.5],
    "torso": [4,7],
    "boots": [0.5, 1.1],
    "gloves": [1, 2],
    "amulet": [1, 2],
    }

    ignore_classes = {
        "paladyn: przysięga niewzruszonego": {"light": "full", "medium": "full", "heavy": "half"},
        "paladyn: przysięga obrońcy uciśnionych": {"light": "half", "medium": "half", "heavy": "half"},
        "paladyn: przysięga miecza": {"light": "half", "medium": "half", "heavy": "half"},
        "upadły paladyn: przysięga niewzruszonego": {"light": "5x", "medium": "5x", "heavy": "5x"},
        "upadły paladyn: przysięga obrońcy uciśnionych": {"light": "2x", "medium": "2x", "heavy": "2x"},
    }

    for item in items:
        try:
            item_desc = models.Items.objects.filter(name=item.name).first()

            type = types[f"{item_desc.type.lower()}"]
            if item_desc.weight < type[0]:
                wg_type = "light"
            elif item_desc.weight < type[1]:
                wg_type = "medium"
            else:
                wg_type = "heavy"

            char_class = char.chosen_class.lower()
            if char_class in ignore_classes:
                bonus = ignore_classes[char_class][wg_type]
                if bonus == "full":
                    weight += 0
                elif bonus == "half":
                    weight += item_desc.weight//2
                else:
                    weight += item_desc.weight * int(bonus[0])
            else:
                weight += item_desc.weight
        except:
            pass
        
    return weight 

@register.filter
def dict_get(d, key):
    if d is None:
        return ""
    try:
        return d.get(key, "")
    except AttributeError:
        return ""

@register.filter
def getStatFromItems(charName,statToGet):
    items = models.CharItems.objects.filter(character=charName)
    mod = 0

    for item in items:
        item_details = models.Items.objects.filter(name=item.name).first()
        if item_details.skillStats != None:
            stats = item_details.skillStats.split(';')
            for stat in stats:
                if stat[:-2]==statToGet:
                    mod += int(stat[-2:])

    return mod

@register.filter
def getItemRange(item_name):
    try:
        item = models.Items.objects.filter(name=item_name).first()
        twohanded = item.dualHanded
        type = item.type.lower()
        bonus = 0

        #If custom range is set on item then return it
        if item.range != 0:
            return item.range
        #Else get the category range

        armor = ['helmet','armor','torso','boots','gloves','amulet', 'mount armor']
        ranges = {
            "pistol": 9,
            "kusza refleksyjna": 15,
            "crossbow": 16,
            "heavy crossbow": 17,
            "arbalest": 18,
            "bow": 14,
            "longbow": 16,
            "shortbow": 12,
            "musket": 18,
            "lute": 1,
            "shield": 1,
            "strzelba": 8,
            "krótka strzelba": 5,
            "wand": 12,
            'flamethrower': 5
        }

        if type in ranges.keys():
            return ranges[type]
        
        polearms = ["halberd", "spear", "glaive", "trident", "broń drzewcowa"]
        if type in polearms:
            bonus += 1

        if twohanded:
            return 2+bonus
        else:
            if type in armor:
                return "Brak"
            else:
                return 1+bonus
    except:
        return "?"

@register.filter
def getCharacterName(char_id):
    character = models.Character.objects.filter(id=char_id).first()
    try:
        return character.name
    except:
        return "No character"
    
@register.filter
def getCharacterItems(char_name):
    items = models.CharItems.objects.filter(character=char_name).values()

    return items

#CHARACTER-IS
@register.filter
def isNotEmpty(hand):
    if len(hand)>0:
        return True
    else:
        return False
