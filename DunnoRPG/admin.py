from django.contrib import admin
from . import models
from .services.character_effects import READ_BOOKS_EFFECT

admin.site.register(models.Users)

admin.site.register(models.NPC)

admin.site.register(models.Character)

admin.site.register(models.Mods)

class MutationsAdmin(admin.ModelAdmin):
    list_display = ("name", "effect")
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.order_by('name')
admin.site.register(models.Mutations, MutationsAdmin)

class EqAdmin(admin.ModelAdmin):
    list_display = ("character", "name", "weight", "durability", "amount", "additional_description")
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.order_by('character')  
    def price(self,obj):
        return models.Items.objects.filter(name=obj.name).first().price  
admin.site.register(models.Eq, EqAdmin)

class SkillsAdmin(admin.ModelAdmin):
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.order_by('character','skill')
admin.site.register(models.Skills,SkillsAdmin)

class SkillDescAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "type")
    list_filter = ("category", "type")

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        if db_field.name == 'range' or db_field.name.startswith('range_lvl'):
            kwargs['help_text'] = (
                'Przy trigger_attack wartość dodaje się do zasięgu wybranego ataku bronią. '
                'Bez trigger_attack określa zasięg umiejętności.'
            )
        elif db_field.name.startswith('dmg_type_lvl'):
            kwargs['help_text'] = (
                'Przy trigger_attack oddziel typy obrażeń średnikami. Możesz dodać |onehand '
                '(jednoręczna), |melee (zwarcie), |range (dystansowa) lub |gun (palna), '
                'np. Kłute;Sieczne|onehand|melee. Puste pole dopuszcza każdą broń.'
            )
        return super().formfield_for_dbfield(db_field, request, **kwargs)

    fieldsets = (
        (None, {"fields": ("name", "category", "type", "desc", "restrictions", "cost", "use_cost", "useAmount")}),
        *((f"Poziom {level}", {"fields": (
            f"level{level}", (f"reqs{level}", f"useslvl{level}"),
            (f"range_lvl{level}", f"dice_lvl{level}", f"ap_lvl{level}", f"needed_acc_lvl{level}"),
            (f"dmg_type_lvl{level}", f"trigger_attack_lvl{level}", f"use_ammo_lvl{level}"), f"effects_lvl{level}",
        )}) for level in range(1, 5)),
        ("Parametry ogólne", {"fields": ("range", "requiredCel", "dice", "ap"), "classes": ("collapse",)}),
    )

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.order_by('name','category')
admin.site.register(models.Skills_Decs, SkillDescAdmin)

class ItemsAdmin(admin.ModelAdmin):
    list_display = ("name", "rarity",'dualHanded','found','unobtainable','price')
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.order_by('name','rarity')
admin.site.register(models.Items, ItemsAdmin)

class CharItemsAdmin(admin.ModelAdmin):
    list_display = ("character", "name", 'durability', 'maxDurability', 'hand', 'position', 'additional_description')
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.order_by('character','name')
    def maxDurability(self, obj):
        try:
            return models.Items.objects.filter(name=obj.name).first().maxDurability
        except:
            return "Error"
admin.site.register(models.CharItems, CharItemsAdmin)

admin.site.register(models.Races)

class ImagesAdmin(admin.ModelAdmin):
    list_display = ("name", "chapter", "visible")
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.order_by('chapter', 'name')
admin.site.register(models.Images, ImagesAdmin)

admin.site.register(models.GameSettings)

class EffectsAdmin(admin.ModelAdmin):
    list_display = ("character", "name", 'time')

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.order_by('character','name')

    def has_change_permission(self, request, obj=None):
        return (obj is None or obj.name != READ_BOOKS_EFFECT) and super().has_change_permission(request, obj)

    def has_delete_permission(self, request, obj=None):
        return (obj is None or obj.name != READ_BOOKS_EFFECT) and super().has_delete_permission(request, obj)

    def get_deleted_objects(self, objs, request):
        return super().get_deleted_objects([obj for obj in objs if obj.name != READ_BOOKS_EFFECT], request)

    def delete_queryset(self, request, queryset):
        super().delete_queryset(request, queryset.exclude(name=READ_BOOKS_EFFECT))

admin.site.register(models.Effects, EffectsAdmin)

admin.site.register(models.Effects_Decs)

class RequestAdmin(admin.ModelAdmin):
    list_display = ("from_user", "title", 'model', 'character_name')
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.order_by('from_user')
    def character_name(self,obj):
        try:
            return models.Character.objects.filter(id=obj.char_id).first().name
        except:
            return None
admin.site.register(models.Requests, RequestAdmin)

class CitiesAdmin(admin.ModelAdmin):
    list_display = ("city_name", "discount", "allfree", "healer", "repair", "visiting")
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.order_by('-visiting')
admin.site.register(models.Cities, CitiesAdmin)

admin.site.register(models.Classes)
