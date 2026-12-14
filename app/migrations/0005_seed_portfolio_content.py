
from django.db import migrations


PROJECTS = [
    {
        "title": "Antra Dhaba",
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
        "image": "",
        "github_link": "https://github.com/Sumit-kumar45/antra-dhaba",
        "featured": True,
    },
    {
        "title": "Hungry Monster – Recipe Web App",
        "kicker": "Recipe search",
        "description": (
            "A recipe site where someone can search a meal, read the ingredient list, "
            "and watch the video. The interface is Bootstrap and JavaScript. Search "
            "results come from TheMealDB, with Node.js and MongoDB on the backend."
        ),
        "highlights": "",
        "stack": "JavaScript, Bootstrap, Node.js, MongoDB",
        "image": "projects/recipe_home.png",
        "github_link": "https://github.com/Sumit-kumar45/Recipe-Website",
        "featured": False,
    },
    {
        "title": "EduQueryBot – AI Chatbot",
        "kicker": "College chatbot",
        "description": (
            "A chatbot for college questions. It matches a question against training "
            "intents with Python, NLTK, and TensorFlow, then answers from that file "
            "instead of a person on the help desk."
        ),
        "highlights": "",
        "stack": "Python, NLTK, TensorFlow",
        "image": "",
        "github_link": "https://github.com/Sumit-kumar45/My-first-Project",
        "featured": False,
    },
]

SKILLS = [
    ("Python", "Intermediate"),
    ("Django", "Beginner"),
    ("HTML", "Intermediate"),
    ("CSS", "Intermediate"),
    ("JavaScript", "Intermediate"),
    ("SQL", "Beginner"),
    ("Bootstrap", "Intermediate"),
    ("Git", "Project use"),
    ("Node.js", "Project use"),
    ("MongoDB", "Project use"),
    ("NLTK", "Project use"),
    ("TensorFlow", "Project use"),
]


def seed_portfolio(apps, schema_editor):
    Project = apps.get_model("app", "Project")
    Skill = apps.get_model("app", "Skill")

    for data in PROJECTS:
        title = data["title"]
        defaults = {key: value for key, value in data.items() if key != "title"}
        Project.objects.update_or_create(
            title=title,
            defaults=defaults,
        )

    for name, level in SKILLS:
        Skill.objects.update_or_create(
            name=name,
            defaults={"level": level},
        )


class Migration(migrations.Migration):

    dependencies = [
        ("app", "0004_alter_project_options"),
    ]

    operations = [
        migrations.RunPython(seed_portfolio, migrations.RunPython.noop),
    ]
