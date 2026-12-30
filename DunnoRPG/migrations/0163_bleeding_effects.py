from django.db import migrations


def add_bleeding_effects(apps, schema_editor):
    definitions = apps.get_model('DunnoRPG', 'Effects_Decs').objects.using(schema_editor.connection.alias)
    for name, sides in (('Krwawienie', 6), ('MocneKrwawienie', 8), ('ObfiteKrwawienie', 10)):
        actions = f'damageAll|ignoreArmor-K{sides}'
        definition = definitions.filter(name=name).order_by('pk').first()
        if definition is None:
            definitions.create(
                name=name,
                category='Obrażenia',
                desc=f'K{sides} prawdziwych obrażeń na początku następnej tury celu.',
                actions=actions,
            )
        elif not definition.actions:
            definition.actions = actions
            definition.save(update_fields=['actions'])


class Migration(migrations.Migration):
    dependencies = [('DunnoRPG', '0162_repair_shop_name_help')]
    operations = [migrations.RunPython(add_bleeding_effects, migrations.RunPython.noop)]
