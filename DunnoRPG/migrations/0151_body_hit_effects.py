from django.db import migrations


def add_body_hit_effects(apps, schema_editor):
    definitions = apps.get_model('DunnoRPG', 'Effects_Decs').objects.using(schema_editor.connection.alias)
    for name, desc, actions in (
        ('Duże Utrudnienie', 'Dodatkowe K12 odejmowane od wyniku.', 'disadvantageAll-K12'),
        ('Uszkodzona lewa ręka', 'Lewa ręka jest niezdolna do użycia.', 'disableHand-Left'),
        ('Uszkodzona prawa ręka', 'Prawa ręka jest niezdolna do użycia.', 'disableHand-Right'),
        ('Uszkodzona noga', 'Jedna uszkodzona noga zmniejsza Mobilność o połowę i utrudnia uniki. Dwie ograniczają Mobilność do 1 i uniemożliwiają uniki.', 'injuredLeg'),
    ):
        definitions.get_or_create(name=name, defaults={'category': 'Walka', 'desc': desc, 'actions': actions})


class Migration(migrations.Migration):
    dependencies = [('DunnoRPG', '0150_character_deferred_limb_damage')]
    operations = [migrations.RunPython(add_body_hit_effects, migrations.RunPython.noop)]
