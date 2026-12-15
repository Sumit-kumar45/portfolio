from django.db import migrations


def fix_hungry_monster_image_path(apps, schema_editor):
    Project = apps.get_model("app", "Project")
    Project.objects.filter(
        title="Hungry Monster – Recipe Web App",
        image="projects/recipe_home.png",
    ).update(image="recipe_home.png")


def reverse_fix_hungry_monster_image_path(apps, schema_editor):
    Project = apps.get_model("app", "Project")
    Project.objects.filter(
        title="Hungry Monster – Recipe Web App",
        image="recipe_home.png",
    ).update(image="projects/recipe_home.png")


class Migration(migrations.Migration):
    dependencies = [
        ("app", "0005_seed_portfolio_content"),
    ]

    operations = [
        migrations.RunPython(
            fix_hungry_monster_image_path,
            reverse_fix_hungry_monster_image_path,
        ),
    ]
