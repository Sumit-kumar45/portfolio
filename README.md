# Sumitraj Kumar — Developer Portfolio

A personal developer portfolio built with **Python and Django**. It presents selected web-development projects, technical skills, project case studies, and an AI & Data Science Lab.

**Live portfolio:** https://portfolio-9hff.onrender.com  
**Source code:** https://github.com/Sumit-kumar45/portfolio

## Highlights

- Responsive portfolio homepage with an introduction, skills, and featured projects.
- Dedicated project detail pages with problem statements, implementation approach, workflows, and lessons learned.
- AI & Data Science Lab at `/lab/` with interactive browser-side demonstrations.
- Django admin models for managing project and skill content.
- SEO support through canonical metadata, sitemap, and robots.txt.
- Production deployment support for Render, PostgreSQL, WhiteNoise, and optional Supabase-compatible media storage.

## Technology

| Area | Tools |
| --- | --- |
| Backend | Python, Django 5.2 |
| Frontend | HTML, CSS, JavaScript, Bootstrap |
| Database | SQLite for local development; PostgreSQL when `DATABASE_URL` is configured |
| Static assets | Django static files, WhiteNoise |
| Media storage | Local filesystem in development; optional Supabase Storage (S3-compatible) |
| Deployment | Render, Gunicorn |
| Quality checks | GitHub Actions, Django system checks, migration checks |

## Featured projects

### Antra Dhaba
A restaurant ordering and operations platform built with Django. It brings customer ordering, cart and checkout flows, order tracking, kitchen workflows, and restaurant administration together.

- [Live application](https://antradhaba.onrender.com)
- [Repository](https://github.com/Sumit-kumar45/antra-dhaba)

### Hungry Monster
A recipe-discovery project for searching meals, reviewing ingredients, and accessing cooking videos.

- [Repository](https://github.com/Sumit-kumar45/Recipe-Website)

### EduQueryBot
A college-enquiry chatbot built with Python, NLTK, and TensorFlow using intent-based question matching.

- [Repository](https://github.com/Sumit-kumar45/My-first-Project)

## Run locally

Requirements: Python 3.10+ (Python 3.13 is used in CI).

```bash
git clone https://github.com/Sumit-kumar45/portfolio.git
cd portfolio

python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000.

The local default configuration uses SQLite. To manage portfolio content, create an admin user with `python manage.py createsuperuser` and visit `/admin/`.

## Configuration and deployment

The application reads configuration from environment variables. See [`.env.example`](.env.example) for the supported variable names and [`DEPLOYMENT.md`](DEPLOYMENT.md) for the Render, PostgreSQL, and optional Supabase Storage setup.

Never commit real credentials, API keys, database URLs, or private environment files.

## Project structure

```text
app/                    Django models, views, admin, storage helpers
app/migrations/         Database schema and seeded portfolio content
my_portfolio/           Django settings and URL configuration
templates/              Homepage, project case studies, and AI Lab
static/css/              Stylesheets
static/js/               Browser-side interactions and AI Lab demos
media/                   Portfolio screenshots and resume asset
.github/workflows/       Automated Django checks
```

## Quality checks

Run these commands before submitting changes:

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py collectstatic --noinput
python manage.py test
```

GitHub Actions runs the configured Django checks on pushes and pull requests. Add focused automated tests when introducing or changing application behavior.

---

Built and maintained by **Sumitraj Kumar**.
