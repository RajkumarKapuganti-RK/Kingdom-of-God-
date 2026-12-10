# Calvary Temple Content Website

A Django content publishing website with public read-only pages and a private Django administration dashboard.

## Features in this starter release

- Responsive public homepage and navigation.
- Published articles with categories, tags, search and pagination.
- Announcements with start/end dates.
- Static information pages.
- Photo albums and gallery images.
- YouTube video embeds using privacy-enhanced embeds.
- Administrator-managed banners, testimonials and website settings.
- Private contact submissions visible to administrators only.
- Django Admin authentication and permissions; no public content write endpoints.
- Draft and scheduled articles are excluded from public pages and sitemap.
- XML sitemap and robots.txt.
- SQLite local development; PostgreSQL via `DATABASE_URL` in production.
- Optional Cloudinary media storage via `CLOUDINARY_URL`.
- WhiteNoise static file serving and production security settings.

## Requirements

- Python 3.10+
- pip

## Run locally (Windows PowerShell)

```powershell
cd calvary-temple-website
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py makemigrations content
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` for the public site and `http://127.0.0.1:8000/admin/` for administration.

On macOS/Linux, activate with `source .venv/bin/activate` and copy `.env.example` to `.env`.

Django does not automatically load `.env` in this starter. Export the variables in your shell or add `python-dotenv` and load it before deployment. For local development, default settings work without a `.env` file.

## First-time admin setup

1. Run `createsuperuser`.
2. Sign in at `/admin/`.
3. Add a `Website settings` record and update the name, tagline and verified contact details.
4. Add categories and articles. Set an article to **Published** and ensure its publication time is not in the future.
5. Add albums, images, announcements, pages and videos as needed.
6. Create a `StaticPage` with slug `about` and publish it if you want the homepage's About link to work.

Only authenticated staff with the relevant Django model permissions can manage records. Create editor accounts in Django Admin and grant only the required permissions. Do not share the superuser account.

## Production environment variables

Set these in your hosting provider's secret/environment settings:

- `SECRET_KEY`: long random secret, never commit it.
- `DEBUG=False`
- `ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com`
- `CSRF_TRUSTED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com`
- `DATABASE_URL`: PostgreSQL connection URL supplied by your database provider.
- `CLOUDINARY_URL`: optional Cloudinary URL if using Cloudinary media storage.

The app enables HTTPS redirect, secure session/CSRF cookies and HSTS when `DEBUG=False`. Ensure your host terminates HTTPS correctly and your domain is configured before enabling production mode.

## Deploy outline (Render or equivalent)

1. Push this project to a private or public GitHub repository (never commit `.env`, database files, uploaded media or secrets).
2. Create a managed PostgreSQL database and a Django web service.
3. Set the production environment variables above.
4. Use `pip install -r requirements.txt` as the build install command.
5. Use `bash build.sh` as the build command, or run `collectstatic` and `migrate` as separate build steps.
6. Use `gunicorn config.wsgi:application` as the start command.
7. Create a superuser with a one-off shell/console command: `python manage.py createsuperuser`.
8. Configure the custom domain and HTTPS at the hosting provider.
9. Configure Cloudinary for persistent uploaded media. Local filesystem uploads on many ephemeral hosts are not durable.
10. Test public routes, admin permissions, contact submissions, backups and restore procedures.

## Security and operational notes

- The public site exposes only published pages/articles, active announcements, published albums/videos and approved testimonials.
- There are no public create/update/delete routes for content.
- The contact form creates private enquiry records; it does not publish content. Add rate limiting/spam protection before high-volume production use.
- Configure database backups and media backups. Test restoration periodically.
- Use real, authorized images and verified organization details. The default site copy is generic placeholder copy.
- The video module expects valid YouTube URLs. The embed URL parser supports `youtu.be`, `/watch?v=`, `/embed/` and `/shorts/` formats.
- Review legal/privacy requirements and publish an appropriate privacy notice before collecting enquiries.

## Tests

```bash
python manage.py test
```

## Important limitation of this delivered starter

This is an executable first release, not a claim that it has already been deployed to a public domain. Hosting account creation, production database provisioning, Cloudinary credentials, domain purchase/DNS and the initial admin account require your own accounts and authorization. Run the tests and complete deployment configuration before public launch.
