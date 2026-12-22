from django.shortcuts import render, get_object_or_404
from django.core.files.storage import default_storage
from .models import Project, Skill

SKILL_NOTES = {
    "Python": "Core language used across backend and AI-related projects.",
    "Django": "Building database-backed web applications and admin workflows.",
    "JavaScript": "Client-side interactions and dynamic web interfaces.",
    "HTML": "Semantic structure and accessible page layouts.",
    "CSS": "Responsive layouts, visual systems and interface styling.",
    "Bootstrap": "Responsive UI components used in Hungry Monster.",
    "SQL": "Working with relational data and application records.",
    "Git": "Version control and project collaboration workflows.",
    "Node.js": "Backend runtime used in Hungry Monster.",
    "MongoDB": "Document database used for recipe data.",
    "NLTK": "Natural-language processing in the college inquiry chatbot.",
    "TensorFlow": "Used in the intent-matching chatbot project.",
    "NumPy": "Working with arrays and numerical operations.",
    "Pandas": "Working with tabular data and data analysis.",
    "Matplotlib": "Creating charts and visual representations of data.",
}

SKILL_GROUPS = [
    ("Programming", ["Python", "JavaScript", "HTML", "CSS"]),
    ("Backend & Web", ["Django", "Node.js", "Bootstrap"]),
    ("Data & AI", ["NumPy", "Pandas", "Matplotlib", "NLTK", "TensorFlow"]),
    ("Databases & Tools", ["SQL", "MongoDB", "Git"]),
]


def home(request):
    skills = {skill.name: skill for skill in Skill.objects.all()}
    groups = []
    used = set()

    for label, names in SKILL_GROUPS:
        items = []
        for name in names:
            # Keep the database as the source of truth for established skills.
            # The three data tools below are included because they are part of
            # the owner's stated current learning/practice experience.
            if name in skills or name in {"NumPy", "Pandas", "Matplotlib"}:
                items.append({
                    "name": name,
                    "note": SKILL_NOTES.get(name, ""),
                    "level": skills[name].level if name in skills else "Used in practice",
                })
                used.add(name)
        if items:
            groups.append({"label": label, "items": items})

    extra = [
        {"name": skill.name, "note": SKILL_NOTES.get(skill.name, ""), "level": skill.level}
        for skill in Skill.objects.all()
        if skill.name not in used
    ]
    if extra:
        groups.append({"label": "Additional tools", "items": extra})

    return render(request, "home.html", {
        "projects": Project.objects.all(),
        "skill_groups": groups,
        "resume_url": default_storage.url("resume.pdf"),
    })


CASE_STUDIES = {
    "antra": {
        "eyebrow": "FULL-STACK WEB APPLICATION",
        "subtitle": "A restaurant ordering and operations platform connecting customer ordering with kitchen and owner workflows.",
        "problem": "A restaurant website needs to do more than display a menu. Customers need a clear way to place and follow orders, while staff need an operational view of incoming orders and owners need control over day-to-day settings.",
        "approach": "The project brings these workflows into one Django application: a customer-facing ordering experience, a kitchen dashboard for order progression, and administrative settings for restaurant operations.",
        "workflow": [
            ("01", "Customer experience", "Customers browse the menu, use the cart and checkout flow, and track their orders."),
            ("02", "Kitchen operations", "Staff use a dedicated dashboard to move orders through their status workflow."),
            ("03", "Owner controls", "Restaurant settings cover opening hours, delivery fees, tax and dish availability."),
            ("04", "Notifications and access", "The project description documents order-status emails and account access using username, email or mobile, with OTP reset and failed-attempt lockout."),
        ],
        "engineering": [
            "Django and Python provide the application backend.",
            "SQLite supports the local development setup; production uses PostgreSQL.",
            "Cloudinary provides hosted dish-image storage in the deployed application.",
            "The project separates customer ordering, kitchen work and owner configuration into distinct workflows.",
        ],
        "learning": "This project brings together multiple user roles and operational workflows in one web application. It is a useful demonstration of thinking beyond individual pages toward a complete product experience.",
        "preview": "projects/Screenshot_2026-12-13_230247.png",
        "architecture_note": "The workflow shown here is a product-level view based on the documented features; it is not a generated database schema or a claim about internal service boundaries.",
    },
    "hungry": {
        "eyebrow": "RECIPE DISCOVERY WEB APPLICATION",
        "subtitle": "A recipe website for searching meals, reviewing ingredients and accessing cooking videos.",
        "problem": "Finding a recipe is more useful when the visitor can move from a search to the information needed to prepare the meal. Hungry Monster brings recipe discovery and recipe details into one interface.",
        "approach": "The recorded project description identifies a Bootstrap and JavaScript interface, TheMealDB as the source of search results, and Node.js with MongoDB on the backend.",
        "workflow": [
            ("01", "Search", "A visitor searches for a meal through the website interface."),
            ("02", "Discover", "Search results are sourced from TheMealDB."),
            ("03", "Review", "The visitor can read ingredient information for a selected meal."),
            ("04", "Cook", "The recipe experience also provides access to a cooking video."),
        ],
        "engineering": [
            "Bootstrap is used for the interface styling and responsive components.",
            "JavaScript supports the client-side experience.",
            "TheMealDB supplies recipe search results.",
            "Node.js and MongoDB are identified as the backend technologies in the project description.",
        ],
        "learning": "This project demonstrates connecting a user interface to an external recipe data source and presenting useful structured information to visitors.",
        "preview": "projects/recipe_home.png",
        "architecture_note": "This is a high-level user journey reconstructed from the project description, not a claim about exact API endpoints or database collections.",
    },
    "eduquery": {
        "eyebrow": "NATURAL LANGUAGE PROCESSING PROJECT",
        "subtitle": "A college inquiry chatbot that matches questions against training intents and returns an answer from the configured intent data.",
        "problem": "College inquiries often involve repeated questions. EduQueryBot explores how a chatbot can respond to supported questions using a prepared set of training intents rather than requiring a person to answer each one manually.",
        "approach": "The project description states that questions are matched against training intents using Python, NLTK and TensorFlow, with answers returned from the intent data file.",
        "workflow": [
            ("01", "Ask", "A user submits a college-related question."),
            ("02", "Process language", "NLTK is listed among the tools used for text processing."),
            ("03", "Match intent", "The chatbot uses TensorFlow as part of its intent-matching approach."),
            ("04", "Respond", "The response is selected from the configured intent data file."),
        ],
        "engineering": [
            "Python is the implementation language recorded for the project.",
            "NLTK is used for natural-language processing tasks.",
            "TensorFlow is used in the intent-matching approach.",
            "The response content is described as coming from the training intents file.",
        ],
        "learning": "This project is an introduction to applying NLP and intent classification to a focused question-answering use case. It also provides a foundation for exploring evaluation, coverage and more advanced conversational systems.",
        "preview": "chat-bot.jpg",
        "architecture_note": "The flow reflects the supplied project description. Model architecture, training metrics and evaluation results have not been added because they were not present in the supplied portfolio source.",
    },
}

def project_detail(request, project_id):
    project = get_object_or_404(Project, pk=project_id)
    title = project.title.lower()
    if "antra" in title:
        case_study = CASE_STUDIES["antra"]
    elif "hungry monster" in title:
        case_study = CASE_STUDIES["hungry"]
    elif "eduquerybot" in title or "chatbot" in title or "chat bot" in title:
        case_study = CASE_STUDIES["eduquery"]
    else:
        case_study = {
            "eyebrow": project.kicker or "DEVELOPMENT PROJECT",
            "subtitle": project.description,
            "problem": project.description,
            "approach": project.description,
            "workflow": [],
            "engineering": [f"{item} is listed in this project's technology stack." for item in project.stack_list],
            "learning": "This project can be expanded with a more detailed technical write-up as implementation notes become available.",
            "preview": "",
            "architecture_note": "Only information stored in the portfolio project record is shown here.",
        }
    return render(request, "project_detail.html", {
        "project": project,
        "case_study": case_study,
        "case_study_preview_url": default_storage.url(case_study["preview"]) if case_study.get("preview") else "",
        "other_projects": Project.objects.exclude(pk=project.pk)[:2],
    })


def ai_lab(request):
    """Render the AI & Data Science lab; the interactive demo runs locally in the browser."""
    eduquery_project = Project.objects.filter(title__icontains="EduQueryBot").first()
    if eduquery_project is None:
        eduquery_project = Project.objects.filter(title__icontains="chatbot").first()
    return render(request, "ai_lab.html", {
        "eduquery_project": eduquery_project,
    })
