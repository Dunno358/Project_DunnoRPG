from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('DunnoRPG', '0149_character_fight_damage_dealt')]

    operations = [
        migrations.AddField(
            model_name='character',
            name='deferred_limb_damage',
            field=models.PositiveIntegerField(default=0),
        ),
    ]
