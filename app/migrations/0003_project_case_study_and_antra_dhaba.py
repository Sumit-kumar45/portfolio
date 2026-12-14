from django.db import migrations, models


def load_projects(apps, schema_editor):
    Project = apps.get_model("app", "Project")
    Skill = apps.get_model("app", "Skill")

    Project.objects.filter(title__startswith="Hungry Monster").update(
        kicker="Recipe search",
        description=(
            "A recipe site where someone can search a meal, read the ingredient list, "
            "and watch the video. The interface is Bootstrap and JavaScript. Search "
            "results come from TheMealDB, with Node.js and MongoDB on the backend."
        ),
        stack="JavaScript, Bootstrap, Node.js, MongoDB",
    )
    Project.objects.filter(title__startswith="EduQueryBot").update(
        kicker="College chatbot",
        description=(
            "A chatbot for college questions. It matches a question against training "
            "intents with Python, NLTK, and TensorFlow, then answers from that file "
            "instead of a person on the help desk."
        ),
        stack="Python, NLTK, TensorFlow",
        image="",
    )

    antra = {
        "kicker": "Restaurant platform",
        "description": (
            "Ordering and management system for a restaurant. Customers browse the "
            "menu and place an order. Staff run the kitchen from their own screen, "
            "and the owner changes hours, fees, and availability without a code change."
        ),
        "highlights": (
            "Menu, cart, checkout, and order tracking for customers\n"
            "Kitchen dashboard for staff to move an order from confirmed to delivered\n"
            "Admin settings for opening hours, delivery fees, tax, and sold-out dishes\n"
            "Order emails to the customer and the owner as the status changes\n"
            "Login by username, email, or mobile, with OTP reset and lockout after failed attempts"
        ),
        "stack": "Django, Python, SQLite, Cloudinary",
        "github_link": "https://github.com/Sumit-kumar45/antra-dhaba",
        "featured": True,
    }
    project, created = Project.objects.get_or_create(title="Antra Dhaba", defaults=antra)
    if not created:
        for key, value in antra.items():
            setattr(project, key, value)
        project.save()

    for name in ("Git", "Node.js", "MongoDB", "NLTK", "TensorFlow"):
        Skill.objects.get_or_create(name=name, defaults={"level": "Project use"})


def unload_projects(apps, schema_editor):
    Project = apps.get_model("app", "Project")
    Skill = apps.get_model("app", "Skill")
    Project.objects.filter(title="Antra Dhaba").delete()
    Skill.objects.filter(name__in=["Git", "Node.js", "MongoDB", "NLTK", "TensorFlow"]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("app", "0002_alter_project_image"),
    ]

    operations = [
        migrations.AddField(
            model_name="project",
            name="featured",
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name="project",
            name="highlights",
            field=models.TextField(blank=True, help_text="One point per line."),
        ),
        migrations.AddField(
            model_name="project",
            name="kicker",
            field=models.CharField(blank=True, max_length=80),
        ),
        migrations.AddField(
            model_name="project",
            name="stack",
            field=models.CharField(blank=True, help_text="Comma-separated.", max_length=200),
        ),
        migrations.RunPython(load_projects, migrations.RunPython.noop),
    ]
