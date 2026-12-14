# Portfolio deployment notes

This repository supports local SQLite and local media during development, with optional hosted PostgreSQL and Cloudinary media for Render.

## Required Render environment variables

Keep credentials in Render Environment only; never commit real secrets.

- `SECRET_KEY`: a newly generated Django secret.
- `DJANGO_DEBUG=False`
- `DJANGO_ALLOWED_HOSTS=portfolio-9hff.onrender.com`
- `CSRF_TRUSTED_ORIGINS=https://portfolio-9hff.onrender.com`

Optional services:
- `DATABASE_URL`: PostgreSQL connection URI.
- `CLOUDINARY_URL`: Cloudinary API environment URL.

If either optional variable is absent, the app falls back to SQLite or local filesystem storage. Those fallbacks are not durable on a free Render web service.

## Render commands

Build command:
```sh
pip install -r requirements.txt && python manage.py collectstatic --noinput
```

Start command when PostgreSQL and Cloudinary are both configured:
```sh
python manage.py migrate --noinput && python manage.py sync_media_to_cloudinary --noinput && gunicorn my_portfolio.wsgi
```

Start command when only PostgreSQL is configured:
```sh
python manage.py migrate --noinput && gunicorn my_portfolio.wsgi
```

Do not use the Cloudinary sync command before setting `CLOUDINARY_URL`; it intentionally stops with a clear error when storage is not configured.

## PostgreSQL with Supabase Free

The Free plan currently includes a 500 MB database and 1 GB file storage, but a free project can pause after a week of low activity. It has no automatic backups on the free tier. This is suitable for a personal portfolio or hobby deployment, not a guaranteed always-on production database.

For a Render-hosted Django service, use the **Session pooler** connection string from Supabase's Connect panel. Render's outbound network should be treated as IPv4-only for this setup; the session pooler is available over IPv4. Use the exact host and username copied from the dashboard rather than constructing them.

1. Create a Supabase project in a region reasonably close to the Render service.
2. Set a strong database password and save it securely.
3. Open Connect and select Session pooler.
4. Copy the PostgreSQL URI and percent-encode reserved characters in the password.
5. Add the complete URI to Render as `DATABASE_URL`.
6. Deploy, then verify that the `migrate` command completes and the homepage responds with HTTP 200.

The existing Render SQLite database is ephemeral and may not contain important admin-created data. The seeded portfolio projects and skills are recreated by migration 0005. Export any manual changes before switching databases.

## Cloudinary media storage

Cloudinary Free currently includes 25 monthly credits. A credit represents 1,000 transformations or 1 GB of storage or image bandwidth; combined usage consumes credits. Monitor usage in Cloudinary's console.

1. Create a Cloudinary account.
2. Copy the API environment URL from the Cloudinary console.
3. Add it to Render as `CLOUDINARY_URL`.
4. Deploy the storage configuration.
5. Run `python manage.py sync_media_to_cloudinary --noinput` once to upload project image files included in the repository's `media/` directory.
6. Check every project thumbnail and case-study preview before considering the migration complete.

New image uploads through Django admin will use Cloudinary when `CLOUDINARY_URL` is present. Keep your Cloudinary API URL private.

## Data and media migration notes

The migration helper uploads local tracked media files to Cloudinary using the existing names stored on each project. It skips assets that already exist in the cloud and reports local files it cannot find. It does not delete local files.

Do not remove old local media until every asset has been checked on the public site.

## SEO endpoints

- Homepage: `/`
- AI Lab: `/lab/`
- Sitemap: `/sitemap.xml`
- Robots policy: `/robots.txt`

The sitemap includes the homepage, AI Lab and project case studies. Page templates include canonical URLs and Open Graph/Twitter metadata.
