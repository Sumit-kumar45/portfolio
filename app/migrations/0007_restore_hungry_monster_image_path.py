from django.db import migrations


def restore_hungry_monster_image_path(apps, schema_editor):
    Project = apps.get_model("app", "Project")
    Project.objects.filter(
        title="Hungry Monster – Recipe Web App",
        image="recipe_home.png",
    ).update(image="projects/recipe_home.png")


def reverse_restore_hungry_monster_image_path(apps, schema_editor):
    Project = apps.get_model("app", "Project")
    Project.objects.filter(
        title="Hungry Monster – Recipe Web App",
        image="projects/recipe_home.png",
    ).update(image="recipe_home.png")


class Migration(migrations.Migration):
    dependencies = [
        ("app", "0006_fix_hungry_monster_image_path"),
    ]

    operations = [
        migrations.RunPython(
            restore_hungry_monster_image_path,
            reverse_restore_hungry_monster_image_path,
        ),
    ]
