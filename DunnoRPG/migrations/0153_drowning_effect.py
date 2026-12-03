from django.db import migrations


def add_drowning_effect(apps, schema_editor):
    definitions = apps.get_model('DunnoRPG', 'Effects_Decs').objects.using(schema_editor.connection.alias)
    if not definitions.filter(name__iexact='Tonięcie').exists():
        definitions.create(
            name='Tonięcie',
            category='Obrażenia',
            desc='Na początku swojej tury otrzymujesz K6 obrażeń ignorujących pancerz.',
            actions='damageAll|ignoreArmor-K6',
        )


class Migration(migrations.Migration):
    dependencies = [('DunnoRPG', '0152_alter_character_size')]
    operations = [migrations.RunPython(add_drowning_effect, migrations.RunPython.noop)]
