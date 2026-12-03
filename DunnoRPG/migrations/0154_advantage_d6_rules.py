from django.db import migrations


def update_advantage_effects(apps, schema_editor):
    definitions = apps.get_model('DunnoRPG', 'Effects_Decs').objects.using(schema_editor.connection.alias)
    for definition in definitions.all():
        actions = (definition.actions or '').split(';')
        updated = [
            {'disadvantageAll-K12': 'disadvantageAll-2K6', 'advantageAll-K12': 'advantageAll-2K6'}.get(
                action.strip(), action,
            ) for action in actions
        ]
        if updated != actions:
            definition.actions = ';'.join(updated)
            definition.save(update_fields=['actions'])
    definitions.filter(name='Duże Utrudnienie', desc='Dodatkowe K12 odejmowane od wyniku.').update(
        desc='Suma dwóch K6 odejmowana od wyniku, niezależnie od Bilansu Przewagi i Utrudnień.',
    )
    definitions.filter(name='Utrudnienie', desc='Dodatkowe K6 odejmowane od wyniku.').update(
        desc='Dodatkowe K6 odejmowane od wyniku, niezależnie od Bilansu Przewagi i Utrudnień.',
    )
    for name, actions, desc in (
        ('Przewaga', 'advantageAll', 'Dodatkowe K6 dodawane do wyniku, niezależnie od Bilansu Przewagi i Utrudnień.'),
        ('Duża Przewaga', 'advantageAll-2K6', 'Suma dwóch K6 dodawana do wyniku, niezależnie od Bilansu Przewagi i Utrudnień.'),
    ):
        definitions.get_or_create(name=name, defaults={'category': 'Walka', 'actions': actions, 'desc': desc})


class Migration(migrations.Migration):
    dependencies = [('DunnoRPG', '0153_drowning_effect')]
    operations = [migrations.RunPython(update_advantage_effects, migrations.RunPython.noop)]
