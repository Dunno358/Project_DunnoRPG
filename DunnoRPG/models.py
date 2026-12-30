import re

from django.db import models, router, transaction
from django.conf import settings
from django.core.exceptions import ValidationError
from .city_discounts import validate_city_discounts
from .city_shop_names import CITY_SHOP_NAME_KEYS, validate_city_shop_names
from pygments.lexers import get_lexer_by_name
from pygments.formatters.html import HtmlFormatter
from pygments import highlight
from django.shortcuts import get_object_or_404

class NPC(models.Model):
    Health_Points = models.CharField(max_length=255)
    Armor_Points = models.CharField(max_length=255)

class Users(models.Model):
    name = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    role = models.CharField(max_length=10)

class Character(models.Model):
    owner = models.CharField(max_length=100)
    name = models.CharField(max_length=50)
    level = models.IntegerField(default=1)
    exp = models.IntegerField(default=0)
    type = models.CharField(max_length=50, null=True)
    race = models.CharField(max_length=30)
    chosen_class = models.CharField(max_length=80, default='', blank=True)
    inFight = models.BooleanField(default=False)
    fight_exp_gained = models.PositiveIntegerField(default=0)
    fight_damage_taken = models.PositiveIntegerField(default=0)
    fight_damage_dealt = models.PositiveIntegerField(default=0)
    deferred_damage = models.PositiveIntegerField(default=0)
    deferred_limb_damage = models.PositiveIntegerField(default=0)
    round_mobility_bonus = models.IntegerField(default=0)
    fight_start_hp = models.IntegerField(null=True, blank=True)
    fight_initiative = models.IntegerField(null=True, blank=True)
    fight_summary = models.JSONField(default=dict, blank=True)
    size = models.CharField(max_length=5)
    HP = models.IntegerField()
    actionLeft = models.FloatField(default=1.0)
    alcohol = models.CharField(max_length=50, default=0)
    food = models.IntegerField(default=100)
    water = models.IntegerField(default=100)
    fullHP = models.IntegerField(null=True)
    coins = models.FloatField(default=0.0)
    Helmet = models.CharField(max_length=50, blank=True)
    Torso = models.CharField(max_length=50, blank=True)
    Gloves = models.CharField(max_length=50, blank=True)
    Boots = models.CharField(max_length=50, blank=True)
    Side = models.CharField(max_length=50, blank=True)
    INT = models.IntegerField()
    SIŁ = models.IntegerField()
    ZRE = models.IntegerField()
    CHAR = models.IntegerField()
    CEL = models.IntegerField()
    SPO = models.IntegerField(default=0)
    points_left = models.IntegerField(null=True)
    barrier = models.IntegerField(default=0)
    maxBarrier = models.IntegerField(default=0)
    counterName = models.CharField(max_length=50, blank=True, null=True)
    counter = models.IntegerField(default=0)
    counterName2 = models.CharField(max_length=50, blank=True, null=True)
    counter2 = models.IntegerField(default=0)
    advantageBalance = models.IntegerField(default=0)
    mutation = models.TextField(null=True, blank=True) # names separated by ; and functions somewhere will do actions based on names
    anonimity = models.IntegerField(default=0) # boost to staying anonymous when someone tries to recognize you
    weaponBonus = models.IntegerField(null=True)
    preferredWeapons = models.TextField(null=True, blank=True)
    extra_capacity = models.IntegerField(default=0)
    city_bargains = models.TextField(blank=True, null=True) #city_id-item_id-price_for_this_specific_player | so failed bargaining has an effect and not an option to refresh bargain
    notes = models.TextField(blank=True, null=True)
    model_url = models.CharField(max_length=255, blank=True, null=True)
    hidden = models.BooleanField(default=False)

    @property
    def mutation_names(self):
        names = (name.strip() for name in (self.mutation or "").split(";"))
        return [name for name in names if name and name != "-"]

    def save(self, force_insert=False, force_update=False, using=None, update_fields=None):
        if self.pk and self.inFight and (
            update_fields is None or {"exp", "level"}.intersection(update_fields)
        ):
            previous = type(self).objects.using(using or self._state.db).filter(pk=self.pk).values(
                "inFight", "level", "exp", "fight_exp_gained",
            ).first()
            if previous and previous["inFight"]:
                saved_fields = set(update_fields) if update_fields is not None else None
                previous_exp = (previous["level"] - 1) * 100 + previous["exp"]
                level = self.level if saved_fields is None or "level" in saved_fields else previous["level"]
                exp = self.exp if saved_fields is None or "exp" in saved_fields else previous["exp"]
                self.fight_exp_gained = previous["fight_exp_gained"] + max(0, (level - 1) * 100 + exp - previous_exp)
                if saved_fields is not None:
                    update_fields = saved_fields | {"fight_exp_gained"}
        if update_fields is None or "coins" in update_fields:
            self.coins = round(float(self.coins), 1)
        return super().save(
            force_insert=force_insert, force_update=force_update,
            using=using, update_fields=update_fields,
        )

    def __str__(self):
        return f"{self.owner}: {self.name} ({self.id})"

class Mods(models.Model):
    owner = models.CharField(max_length=50, null=True)
    character = models.CharField(max_length=50, null=True)
    field = models.CharField(max_length=10, default='INT')
    value = models.IntegerField(default=0)
    time = models.IntegerField(default=0)
    source = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return f"{self.character} | {self.field}: {self.value}"

class Mutations(models.Model):
    name = models.CharField(max_length=255, null=True)
    description = models.TextField(null=True)
    effect = models.CharField(max_length=255, null=True)

    def __str__(self):
        return f"{self.name}"

class Images(models.Model):
    name = models.CharField(max_length=255, null=True)
    link = models.CharField(max_length=255, null=True)
    chapter = models.CharField(max_length=255, null=True)
    visible = models.BooleanField(default=False)

    def __str__(self):
        return self.name or ""

class GameSettings(models.Model):
    current_chapter = models.CharField(max_length=255, default="Tzeentch")

    def save(self, *args, **kwargs):
        if self.pk != 1 or (
            kwargs.get('update_fields') is not None and 'current_chapter' not in kwargs['update_fields']
        ):
            return super().save(*args, **kwargs)

        db = kwargs.get('using') or router.db_for_write(type(self), instance=self)
        with transaction.atomic(using=db):
            previous = type(self).objects.using(db).select_for_update().filter(pk=self.pk).first()
            super().save(*args, **kwargs)
            if previous and previous.current_chapter != self.current_chapter:
                Eq.objects.using(db).filter(book_trade_locked=True).update(book_trade_locked=False)

    def __str__(self):
        return f"Current chapter: {self.current_chapter}"

class Races(models.Model):
    name = models.CharField(max_length=100)
    size = models.CharField(max_length=5)
    hp = models.IntegerField(default=16) #13/16/19
    statPlus = models.CharField(max_length=255,blank=True)
    statMinus = models.CharField(max_length=255,blank=True)
    Skills = models.CharField(max_length=255,blank=True)
    points_limit = models.IntegerField(null=True)
    desc = models.TextField(blank=True)
    mobilityChange = models.IntegerField(default=0)
    weaponsBonus = models.IntegerField(null=True)
    weaponsPreffered = models.CharField(max_length=255,blank=True,null=True)
    def __str__(self):
        return self.name

class Classes(models.Model):
    name = models.CharField(max_length=200)
    armor_weight = models.CharField(max_length=50,blank=True)
    category = models.CharField(max_length=100,blank=True)
    skills = models.CharField(max_length=255,blank=True)
    positives = models.TextField(blank=True)
    negatives = models.TextField(blank=True)
    desc = models.TextField(blank=True)
    effects = models.CharField(max_length=255,blank=True)
    mods = models.CharField(max_length=200,blank=True)
    hp_mod = models.CharField(max_length=50,blank=True)
    allowed_weapons = models.CharField(max_length=255,blank=True)
    forbidden_skills = models.TextField(blank=True)
    important = models.CharField(max_length=255,blank=True)
    counter = models.CharField(max_length=100, blank=True, null=True)
    gaining = models.TextField(blank=True, null=True)
    losing = models.TextField(blank=True, null=True)
    round_limit = models.IntegerField(blank=True, null=True, help_text="Maksymalna liczba punktów licznika zdobywanych na rundę.")
    max = models.IntegerField(blank=True, null=True, help_text="Maksymalna wartość licznika.")
    def __str__(self):
        return self.name

class Eq(models.Model):
    owner = models.CharField(max_length=100)
    character = models.CharField(max_length=80)
    name = models.CharField(max_length=80)
    type = models.CharField(max_length=80, default='Other')
    weight = models.DecimalField(decimal_places=1, max_digits=50)
    durability = models.IntegerField(default=50)
    amount = models.IntegerField(default=1)
    use_amount = models.IntegerField(null=True, blank=True)
    reloaded = models.BooleanField(default=True)
    additional_description = models.TextField(blank=True)
    book_trade_locked = models.BooleanField(default=False, editable=False)

    def save(self, *args, **kwargs):
        if self._state.adding and self.use_amount is None:
            self.use_amount = Items.objects.filter(name=self.name).values_list('use_amount', flat=True).first()
        super().save(*args, **kwargs)

class Skills(models.Model):
    owner = models.CharField(max_length=50)
    character = models.CharField(max_length=50)
    skill = models.CharField(max_length=50)
    category = models.CharField(max_length=50, null=True)
    level = models.IntegerField(null=True)
    desc = models.TextField(blank=True)
    uses_left = models.IntegerField(default=1)
    added_lvl_info = models.CharField(max_length=255, blank=True) #info how much lvls are added via item skill
    source = models.CharField(max_length=255, default="natural") # natural, natural_free, item:<name>, or book:<level>

    @property
    def book_level(self):
        prefix, _, level = self.source.partition(':')
        return int(level) if prefix == 'book' and level.isdecimal() else None

    def __str__(self):
        return f"{self.character}: {self.skill} lvl.{self.level}"

class Skills_Decs(models.Model):
    WEAPON_CATEGORIES = {
        'melee': 'do walki w zwarciu',
        'range': 'dystansowa',
        'gun': 'palna',
    }
    ACCURACY_DIE = re.compile(r'K([1-9][0-9]*)', re.IGNORECASE | re.ASCII)
    SUBTRACT_DIE = re.compile(r'-([1-9][0-9]*)')
    ACCURACY_HELP = 'Przy trigger_attack wpisz np. K6, aby dodać rzut K6, lub -6, aby go odjąć. Bez trigger_attack wpisz wymagany CEL.'
    DICE_HELP = 'Przy trigger_attack wpisz -6, aby odjąć rzut K6 od rzutu obrażeń broni.'

    name = models.CharField(max_length=100)
    category = models.CharField(max_length = 50, null = True)
    type = models.CharField(max_length=50, null=True, blank=True)
    range_lvl1 = models.IntegerField(null=True, blank=True)
    dice_lvl1 = models.CharField(max_length=50, null=True, blank=True, help_text=DICE_HELP)
    ap_lvl1 = models.IntegerField(null=True, blank=True)
    effects_lvl1 = models.TextField(null=True, blank=True)
    trigger_attack_lvl1 = models.BooleanField(null=True, blank=True)
    use_ammo_lvl1 = models.BooleanField(null=True, blank=True)
    needed_acc_lvl1 = models.CharField(max_length=12, null=True, blank=True, help_text=ACCURACY_HELP)
    dmg_type_lvl1 = models.CharField(max_length=50, null=True, blank=True)
    range_lvl2 = models.IntegerField(null=True, blank=True)
    dice_lvl2 = models.CharField(max_length=50, null=True, blank=True, help_text=DICE_HELP)
    ap_lvl2 = models.IntegerField(null=True, blank=True)
    effects_lvl2 = models.TextField(null=True, blank=True)
    trigger_attack_lvl2 = models.BooleanField(null=True, blank=True)
    use_ammo_lvl2 = models.BooleanField(null=True, blank=True)
    needed_acc_lvl2 = models.CharField(max_length=12, null=True, blank=True, help_text=ACCURACY_HELP)
    dmg_type_lvl2 = models.CharField(max_length=50, null=True, blank=True)
    range_lvl3 = models.IntegerField(null=True, blank=True)
    dice_lvl3 = models.CharField(max_length=50, null=True, blank=True, help_text=DICE_HELP)
    ap_lvl3 = models.IntegerField(null=True, blank=True)
    effects_lvl3 = models.TextField(null=True, blank=True)
    trigger_attack_lvl3 = models.BooleanField(null=True, blank=True)
    use_ammo_lvl3 = models.BooleanField(null=True, blank=True)
    needed_acc_lvl3 = models.CharField(max_length=12, null=True, blank=True, help_text=ACCURACY_HELP)
    dmg_type_lvl3 = models.CharField(max_length=50, null=True, blank=True)
    range_lvl4 = models.IntegerField(null=True, blank=True)
    dice_lvl4 = models.CharField(max_length=50, null=True, blank=True, help_text=DICE_HELP)
    ap_lvl4 = models.IntegerField(null=True, blank=True)
    effects_lvl4 = models.TextField(null=True, blank=True)
    trigger_attack_lvl4 = models.BooleanField(null=True, blank=True)
    use_ammo_lvl4 = models.BooleanField(null=True, blank=True)
    needed_acc_lvl4 = models.CharField(max_length=12, null=True, blank=True, help_text=ACCURACY_HELP)
    dmg_type_lvl4 = models.CharField(max_length=50, null=True, blank=True)
    desc = models.TextField()
    restrictions = models.CharField(max_length=255, default="Uniwersalne") #all for everyone
    use_cost = models.FloatField(default=1.0)
    range = models.IntegerField(null=True, blank=True)
    requiredCel = models.IntegerField(null=True, blank=True)
    dice = models.CharField(max_length=10, null=True, blank=True)
    ap = models.IntegerField(null=True, blank=True)
    level1 = models.TextField(null=True)
    reqs1 = models.CharField(max_length=255, null=True, blank=True)
    useslvl1 = models.IntegerField(null=True, blank=True)
    level2 = models.TextField(null=True, blank=True)
    reqs2 = models.CharField(max_length=255, null=True, blank=True)
    useslvl2 = models.IntegerField(null=True, blank=True)
    level3 = models.TextField(null=True, blank=True)
    reqs3 = models.CharField(max_length=255, null=True, blank=True)
    useslvl3 = models.IntegerField(null=True, blank=True)
    level4 = models.TextField(null=True, blank=True)
    reqs4 = models.CharField(max_length=255, null=True, blank=True)
    useslvl4 = models.IntegerField(null=True, blank=True)
    cost = models.CharField(max_length=20, null=True, blank=True)
    useAmount = models.IntegerField(null=True, blank=True)

    @property
    def is_offensive(self):
        return (self.type or '').strip().casefold() == 'ofensywne'

    @staticmethod
    def weapon_filter_parts(value):
        types, *options = (value or '').split('|')
        allowed = [name.strip() for name in types.split(';') if name.strip()]
        flags = {option.strip().casefold() for option in options if option.strip()}
        return allowed, flags

    def clean(self):
        super().clean()
        errors = {}
        for level in range(1, 5):
            if getattr(self, f'trigger_attack_lvl{level}'):
                damage_field = f'dmg_type_lvl{level}'
                _, flags = self.weapon_filter_parts(getattr(self, damage_field))
                unknown = flags.difference(self.WEAPON_CATEGORIES, {'onehand'})
                if unknown:
                    errors[damage_field] = 'Nieznane filtry broni: ' + ', '.join(sorted(unknown))
            field = f'needed_acc_lvl{level}'
            value = getattr(self, field)
            if value is None or value == '':
                continue
            value = str(value).strip().upper()
            if re.fullmatch(r'[+-]?[0-9]+', value):
                continue
            if getattr(self, f'trigger_attack_lvl{level}') and self.ACCURACY_DIE.fullmatch(value):
                setattr(self, field, value)
            else:
                errors[field] = self.ACCURACY_HELP
        if errors:
            raise ValidationError(errors)

    def attack_parameters(self, level):
        fields = {
            'range': 'range', 'dice': 'dice', 'ap': 'ap', 'needed_acc': 'requiredCel',
            'effects': None, 'trigger_attack': None, 'use_ammo': None, 'dmg_type': None,
        }
        parameters = {}
        for field, legacy in fields.items():
            value = getattr(self, f'{field}_lvl{level}', None)
            if isinstance(value, str):
                value = value.strip() or None
            if value is None and legacy:
                value = getattr(self, legacy)
                if isinstance(value, str):
                    value = value.strip() or None
            parameters[field] = value
        parameters['accuracy_bonus_sides'] = 0
        parameters['damage_penalty_sides'] = 0
        if parameters['trigger_attack']:
            # For weapon attacks dmg_type restricts the weapon, not the resulting damage.
            allowed, flags = self.weapon_filter_parts(parameters['dmg_type'])
            categories = [key for key in self.WEAPON_CATEGORIES if key in flags]
            parameters['weapon_damage_types'] = {name.casefold() for name in allowed}
            parameters['weapon_categories'] = {f'weapon_{key}' for key in categories}
            parameters['one_hand'] = 'onehand' in flags
            parameters['weapon_requirement'] = ' · '.join(filter(None, [
                'jednoręczna' if parameters['one_hand'] else '',
                ' lub '.join(self.WEAPON_CATEGORIES[key] for key in categories),
                ' lub '.join(allowed),
            ]))
            parameters['dmg_type'] = None
            needed_acc = str(parameters['needed_acc'])
            accuracy_bonus = self.ACCURACY_DIE.fullmatch(needed_acc)
            accuracy_penalty = self.SUBTRACT_DIE.fullmatch(needed_acc)
            damage_penalty = self.SUBTRACT_DIE.fullmatch(str(parameters['dice']))
            if accuracy_bonus:
                parameters['accuracy_bonus_sides'] = int(accuracy_bonus[1])
            elif accuracy_penalty:
                parameters['accuracy_bonus_sides'] = -int(accuracy_penalty[1])
            if damage_penalty:
                parameters['damage_penalty_sides'] = int(damage_penalty[1])
        return parameters

    @staticmethod
    def attack_mode(parameters):
        if parameters['trigger_attack'] or parameters['dice'] or parameters['ap'] is not None:
            return 'damage'
        if parameters['needed_acc'] is not None:
            return 'accuracy'
        return 'use'

    def __str__(self):
        return self.name

class Items(models.Model):
    name = models.CharField(max_length=50, null=True)
    type = models.CharField(max_length=50, null=True)
    category = models.CharField(max_length=50, null=True, blank=True)
    rarity = models.CharField(max_length=50, null=True)
    dualHanded = models.BooleanField(default=False)
    desc = models.TextField(null=True)

    on_use = models.CharField(max_length=150, null=True, blank=True)
    use_info = models.CharField(max_length=255, null=True, blank=True)
    use_cost = models.CharField(max_length=30, null=True, blank=True)  # half/full as full action and half action
    use_amount = models.IntegerField(null=True, blank=True)
    
    ammo_type = models.CharField(max_length=50, null=True, blank=True)
    
    dmg_type = models.CharField(max_length=50, null=True, blank=True)

    armor_weight = models.CharField(max_length=50, blank=True)
    
    dmgDice = models.CharField(max_length=50, default="1K10") # nKx where n is number of dices and x is which dice
    dmgModifier = models.FloatField(default=1) #for ammo
    AP = models.IntegerField(default=0)

    range = models.IntegerField(default=0)
    armor = models.IntegerField(default=0)
    block = models.IntegerField(default=0)
    weight = models.DecimalField(decimal_places=1, max_digits=50, default=1)
    neededAccuraccy = models.IntegerField(default=6)
    maxDurability = models.IntegerField(default=50)

    skill = models.TextField(blank=True)
    hiddenSkill = models.TextField(blank=True)
    grantedSkills = models.CharField(max_length=250, null=True, blank=True)
    skillStats = models.CharField(max_length=250, null=True, blank=True)
    skillEffects = models.CharField(max_length=250, null=True, blank=True)

    size = models.FloatField(default=1)
    extra_capacity = models.IntegerField(default=0)
    mobility = models.IntegerField(default=0)

    effectsAfterPen = models.TextField(blank=True,null=True)
    effectsAlways = models.TextField(blank=True,null=True)

    altAttack = models.CharField(max_length=250, default='None')
    additionalInfo = models.TextField(blank=True,null=True)

    price = models.FloatField(default=0.0)
    found = models.BooleanField(default=False) #To be deleted
    unobtainable = models.BooleanField(default=False)

    def __str__(self):
        if self.dualHanded == True:
            return f"{self.name} [Dual handed]"
        return f"{self.name}"

class CharItems(models.Model):
    owner = models.CharField(max_length = 80)
    character = models.CharField(max_length = 150)
    category = models.CharField(max_length = 50, null=True)
    on_use = models.CharField(max_length = 150, null=True)
    use_cost = models.CharField(max_length=30, null=True)
    use_amount = models.IntegerField(null=True, blank=True)
    effectsafterpen = models.CharField(max_length = 150, null=True)
    effectsall = models.CharField(max_length = 150, null=True)
    name = models.CharField(max_length = 150, null=True, blank=True)
    durability = models.IntegerField(default=50, null=True, blank=True)
    hand = models.CharField(max_length = 10, default='Left', null=True, blank=True)
    position = models.CharField(max_length = 20, null=True, blank=True)
    reloaded = models.BooleanField(default=True)
    additional_description = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        if self._state.adding and self.use_amount is None:
            self.use_amount = Items.objects.filter(name=self.name).values_list('use_amount', flat=True).first()
        super().save(*args, **kwargs)

    def __str__(self):
        max_durability = get_object_or_404(Items, name=self.name).maxDurability
        return f"[{self.character}] {self.name} ({self.durability}/{max_durability}) [{self.hand}]"

class GM(models.Model):
    session_stopped = models.BooleanField(default=True)

class GMNotes(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField(blank=True)

class Effects(models.Model):
    owner = models.CharField(max_length = 150)
    character = models.CharField(max_length = 150)
    name = models.CharField(max_length = 150)
    desc = models.TextField(blank=True)
    time = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.character}: {self.name} ({self.time})"
    
class Effects_Decs(models.Model):
    name = models.CharField(max_length = 150)
    category = models.CharField(max_length = 150)
    desc = models.TextField()
    bonus = models.IntegerField(default=0)
    actions = models.TextField(blank=True)
    def __str__(self):
        return self.name
    
class Requests(models.Model):
    from_user = models.CharField(max_length = 150)
    char_id = models.IntegerField(null=True)
    objects_model = models.CharField(max_length = 150, default='Items')
    object1_id = models.IntegerField(default=0)
    object2_id = models.IntegerField(default=0)
    model = models.CharField(max_length = 150)
    field = models.CharField(max_length = 150, null=True, blank=True)
    title = models.CharField(max_length = 150)
    amount = models.IntegerField(default=1)
    
class Cities(models.Model):
    city_name = models.CharField(max_length = 150)
    items = models.TextField()
    allfree = models.BooleanField(default=False, verbose_name="Wszystkie przedmioty za darmo")
    discount = models.TextField(
        default="", blank=True, verbose_name="Zniżki przy zakupie (%)",
        help_text="Np. Kowal-10;Kupiec-15;Stoisko z eliksirami-20. "
        "Pominięte sklepy nie mają zniżki. Zniżki są naliczane przed premią za charyzmę. "
        "all-20 daje 20% rabatu wszędzie; wpis dla sklepu zastępuje rabat all. "
        "Sklepy: Kowal, Łuczarz, Rusznikarz, Kramarz muzyczny, Płatnerz, Krawiec, Jubiler, "
        "Karczma, Stoisko z eliksirami, Myśliwy, Kupiec, Handlarz zwierząt.",
        validators=[validate_city_discounts],
    )
    shop_names = models.TextField(
        default="", blank=True, verbose_name="Własne nazwy handlarzy",
        help_text=(
            "Np. Kowal:Broń,Płatnerz:Pancerze. Wpisy oddziel przecinkiem lub średnikiem. "
            "Pominięte miejsca zachowują domyślne nazwy. Dostępne nazwy to "
            f"{', '.join(CITY_SHOP_NAME_KEYS)}."
        ),
        validators=[validate_city_shop_names],
    )
    healer = models.BooleanField(default=True, verbose_name="Uzdrowiciel")
    repair = models.BooleanField(default=True, verbose_name="Naprawa")
    visiting = models.BooleanField(default=False)

    def __str__(self):
        return self.city_name
