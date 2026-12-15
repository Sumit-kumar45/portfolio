# Portfolio deployment notes

This repository supports local SQLite and local media during development, with optional hosted PostgreSQL and Supabase Storage for Render.

## Required Render environment variables

Keep credentials in Render Environment only; never commit real secrets.

- `SECRET_KEY`: a newly generated Django secret.
- `DJANGO_DEBUG=False`
- `DJANGO_ALLOWED_HOSTS=portfolio-9hff.onrender.com`
- `CSRF_TRUSTED_ORIGINS=https://portfolio-9hff.onrender.com`

Optional hosted database:
- `DATABASE_URL`: PostgreSQL connection URI from Supabase.

Optional hosted media (all six variables are required to activate this backend):
- `SUPABASE_STORAGE_ENDPOINT_URL`
- `SUPABASE_STORAGE_REGION`
- `SUPABASE_STORAGE_BUCKET`
- `SUPABASE_STORAGE_ACCESS_KEY_ID`
- `SUPABASE_STORAGE_SECRET_ACCESS_KEY`
- `SUPABASE_STORAGE_PUBLIC_URL_BASE`

If the database URI is absent, the app falls back to SQLite. If the storage variables are incomplete, it falls back to local filesystem media. Those local fallbacks are not durable on a free Render web service.

## Render commands

Build command:
```sh
pip install -r requirements.txt && python manage.py collectstatic --noinput
```

Recommended start command:
```sh
python manage.py migrate --noinput && python manage.py bootstrap_admin --optional && python manage.py sync_media_to_supabase --noinput --optional && gunicorn my_portfolio.wsgi
```

The optional admin-bootstrap flag skips safely when no initial admin credentials are configured. To create the first admin account on a new database, temporarily add `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL` (optional) and `DJANGO_SUPERUSER_PASSWORD` to Render Environment, deploy once, then remove those three variables. The account remains in PostgreSQL after the variables are removed. Never commit the password.

The optional media-sync flag skips the upload step when Supabase Storage is not configured. Once configured, it uploads all files in the repository's `media/` directory if they are not already present.

## PostgreSQL with Supabase Free

Supabase Free currently includes a 500 MB Postgres database and 1 GB file storage, with up to two active free projects. Free projects may pause after a week of low activity and the Free plan does not include automatic backups. This is suitable for a personal portfolio or hobby project, not a guaranteed always-on production database.

For a Render-hosted Django service, choose the **Session pooler** connection string from Supabase's Connect panel. The shared session pooler is IPv4-accessible. Use the exact host, port, username and database name copied from the dashboard; do not construct the pooler hostname yourself.

1. Create a Supabase project.
2. Set a strong database password and save it securely.
3. Open Connect and select Session pooler.
4. Copy the PostgreSQL URI. Percent-encode reserved characters in the password.
5. Add the URI to Render as `DATABASE_URL`.
6. Deploy and verify migrations complete and the homepage responds with HTTP 200.

The existing Render SQLite database is ephemeral. Migration 0005 recreates the default portfolio projects and skills on a new database. Export any manually added admin content before switching if you need to retain it.

## Supabase Storage

1. In Supabase, open Storage and create a bucket named `portfolio-media`.
2. Make the bucket public so project images can be read by site visitors.
3. Open Storage > Configuration > S3 and enable the S3 protocol.
4. Generate an S3 access key and secret key. These credentials have broad server-side storage access and must never be exposed in browser code or committed to GitHub.
5. Copy the S3 endpoint and region exactly from the dashboard.
6. Add these Render environment variables:
   - `SUPABASE_STORAGE_ENDPOINT_URL`: the S3 endpoint shown by Supabase, usually using the `.storage.supabase.co/storage/v1/s3` host.
   - `SUPABASE_STORAGE_REGION`: exact region identifier shown in S3 settings.
   - `SUPABASE_STORAGE_BUCKET=portfolio-media`
   - `SUPABASE_STORAGE_ACCESS_KEY_ID`: generated S3 access key.
   - `SUPABASE_STORAGE_SECRET_ACCESS_KEY`: generated S3 secret.
   - `SUPABASE_STORAGE_PUBLIC_URL_BASE`: `https://YOUR_PROJECT_REF.supabase.co/storage/v1/object/public/portfolio-media`
7. Deploy. The start command uploads the tracked media assets. Check every project card, case-study image and resume link on the public site.

The storage backend uses a public bucket for read access and server-only S3 credentials for uploads. Do not place those credentials in JavaScript or HTML.

## Data and media migration notes

The seeded portfolio projects and skills are recreated by migration 0005. The media sync helper uploads files from the repository's `media/` directory to Supabase Storage and skips files already present. It does not delete local files.

Do not remove the local `media/` files until every image and the public resume link have been checked on the live site.

## SEO endpoints

- Homepage: `/`
- AI Lab: `/lab/`
- Sitemap: `/sitemap.xml`
- Robots policy: `/robots.txt`

The sitemap includes the homepage, AI Lab and project case studies. Page templates include canonical URLs and Open Graph/Twitter metadata.
