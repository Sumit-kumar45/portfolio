# Portfolio deployment notes

## Environment variables

Keep credentials in Render Environment, never in GitHub.

Required for the Render web service:
- SECRET_KEY: a newly generated Django secret.
- DJANGO_DEBUG=False
- DJANGO_ALLOWED_HOSTS=portfolio-9hff.onrender.com
- CSRF_TRUSTED_ORIGINS=https://portfolio-9hff.onrender.com

Optional persistent services:
- DATABASE_URL: PostgreSQL connection URI from the database provider.
- CLOUDINARY_URL: Cloudinary API environment URL from the Cloudinary console.

The application intentionally keeps SQLite and local file storage as fallbacks for local development.

## Render commands

Build command:
```sh
pip install -r requirements.txt && python manage.py collectstatic --noinput
```

Start command after DATABASE_URL is configured:
```sh
python manage.py migrate --noinput && python manage.py sync_media_to_cloudinary --noinput && gunicorn my_portfolio.wsgi
```

The media synchronization command requires CLOUDINARY_URL. Do not add it to the start command until Cloudinary has been configured.

## Supabase PostgreSQL

1. Create a Supabase project on the Free plan.
2. In Project Settings / Database, obtain the connection string and use the appropriate connection mode for an external host.
3. Add it to Render as DATABASE_URL. Do not commit it.
4. Deploy and verify migrations complete before checking the website.
5. Free projects can pause after a week of low activity; this is a hobby-tier constraint, not a guaranteed always-on production database.

The existing Render SQLite database is ephemeral. Before switching, export any records you have added manually. The seeded portfolio projects and skills are recreated by migration 0005.

## Cloudinary media

1. Create a Cloudinary account and choose the free Image & Video plan.
2. Copy the API environment URL to Render as CLOUDINARY_URL.
3. Deploy the code with the storage setting enabled.
4. The startup media sync uploads project image files that are tracked in the repository's media directory.
5. Confirm every project thumbnail and case-study preview before removing any local media.

Cloudinary free usage is subject to monthly credits and usage limits.

## SEO checks

- Homepage: /
- AI Lab: /lab/
- Sitemap: /sitemap.xml
- Robots: /robots.txt

After deployment, open these routes and verify that the sitemap lists the homepage, AI Lab and project case studies.
