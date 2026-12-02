# StaDry Restorations Website: To-Do List

Review date: 2026-12-02 (dev server run, every page screenshotted on desktop and mobile)

**Verdict:** The design is about 85% done and looks professional. Before it goes live, it needs
bug fixes, real content in place of test data, SEO, tests and deployment setup.

---

## 0. Fix first (blocking / security)

- [ ] **SECURITY: `MEDIA_ROOT = BASE_DIR` exposes the whole project.** `http://localhost:8010/media/.env`
      returns the secret key and the database password. Set `MEDIA_ROOT = BASE_DIR / 'media'` and move the uploaded
      folders (`carousel/`, `projects/`, `restoration_team/`, `services/`, `certifications/`,
      `restoration_projects/`, `CACHE/`) into `media/`. Then update the database paths if needed and rotate `SECRET_KEY`.
- [ ] **`.env` ALLOWED_HOSTS format:** `ALLOWED_HOSTS=['*']` makes every page return 400, because `settings.py`
      splits on commas. Use `ALLOWED_HOSTS=localhost,127.0.0.1` (and the real domain later).
- [ ] **JS errors on every page** (`static/core/js/main.js`):
  - [ ] line 48: `.querySelector('.nav-link')` should be `'.header__nav-link'` (null `setAttribute` crash)
  - [ ] lines 532/540: `restart()` is undefined in the reviews carousel and should be `restartProcess()`
  - [ ] line 331: `item.length` should be `items.length` (gallery "View more" crash)
- [ ] Home page requests a missing file (404 in the browser console); find it and fix the path.
- [ ] `stadryrestoration/urls.py`: remove the stray `from django import core`.
- [ ] `templates/core/base.html` typos:
  - [ ] `site_setting.adress` should be `address` (the Get Directions link is missing the street)
  - [ ] `itemtype="ttps://schema.org/BreadcrumbList"` should be `https://`
  - [ ] `referrerpolicy="trict-origin..."` should be `strict-origin-when-cross-origin`
  - [ ] Footer Services list: the `<ul>` is opened inside the `{% for %}` loop (invalid HTML)
  - [ ] Social icons link to empty `href` when a URL is blank; wrap each in `{% if %}`
- [ ] Footer Google Map iframe fails to load (blank gap above "Get Directions"). Check that the Maps Embed API is
      enabled and that the key's HTTP-referrer restrictions include localhost and the future domain.
- [ ] Commit or discard the uncommitted changes (`settings.py`, `urls.py`, `views.py`, `requirements.txt`,
      new `400/403/404/500` templates).

## 1. Design / fonts / content polish

- [ ] Decide on fonts. Currently **Poppins** (headings) and **Inter** (body), with blue accent `#008FFF` and navy
      `rgb(20 46 73)`. To change them, edit the Google Fonts `<link>` in `base.html` and
      `--font-heading` / `--font-body` in `styles.css`.
- [ ] Brand color check: does `#008FFF` blue match the company's logo and branding?
- [ ] Add a real logo (the header is text only) and a favicon.
- [ ] Replace test data in the admin: reviews "Testing 1", "Testing 2", "John Doe".
- [ ] Review cards: the stars touch the top edge of the card, so add top padding.
- [ ] Add more blog posts (only 1 is published) and more gallery projects.
- [ ] Copy typos:
  - [ ] About page: "bulit" → "built", "contactor" → "contractor", "last relationships" → "lasting relationships"
  - [ ] Team: confirm the spelling "Rhona Gunzman" (the image file is `rhona_guzman.jpg`)
  - [ ] Home page: "Wanna learn more" → "Want to learn more"; "Simple 3 - Step" → "Simple 3-Step"
  - [ ] Contact page: "If you recently had a problem in your home? Don't wait." needs rewording
- [ ] About page: the "roofing website" and "siding and painting website" text should be real links.
- [ ] Contact form "Requested Service" placeholder shows `---------`; change it to "Choose a service…".
- [ ] Mobile pass: check every page at 390px wide (the home page looked good).

## 2. Domain name

- [ ] Choose and buy the domain (Route 53 or another registrar).
- [ ] Add the domain to `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS`.
- [ ] Set up a business email on the domain (optional).
- [ ] Restrict the Google Maps API key to the domain.

## 3. SEO (currently none: every page has the same `<title>` and no meta description)

- [ ] A unique `{% block title %}` on every template (e.g. "Water Damage Restoration in Wilson, NC | StaDry")
- [ ] A `{% block meta_description %}` on every page (services and posts can use `short_description` / `excerpt`)
- [ ] A canonical URL tag
- [ ] Open Graph and Twitter card tags (title, description, image) for link previews
- [ ] `sitemap.xml` via `django.contrib.sitemaps` (static pages, services, blog posts); currently 404
- [ ] `robots.txt` that points to the sitemap; currently 404
- [ ] JSON-LD `LocalBusiness` / `HomeAndConstructionBusiness` schema (name, address, phone, hours, service areas)
- [ ] JSON-LD `Article` on blog posts, `Service` on service pages
- [ ] Fix the invalid `itemprop="blog-title__headline"` on blog detail (should be `headline`)
- [ ] Alt text on every image (fill `alt_text` in the admin)
- [ ] Optional service-area landing pages (e.g. "/water-damage-raleigh-nc/")
- [ ] After launch: Google Search Console, Google Business Profile, submit the sitemap

## 4. Testing (currently 0 tests)

- [ ] `core/tests.py`: every page returns 200; unknown slugs return 404
- [ ] Contact form: valid submission saves a `Customer`; invalid one shows errors; `/contact/api/` returns 200/400 JSON
- [ ] Unpublished posts and projects, and inactive services, are hidden
- [ ] `SiteSetting.grouped_hours()` groups days correctly
- [ ] `python manage.py check --deploy` passes with DEBUG off
- [ ] Manual: Lighthouse (performance, SEO, accessibility), and checks in Chrome, Safari and mobile
- [ ] Email notification to the office when a contact form is submitted (not built yet)
- [ ] Spam protection on the contact form (honeypot or reCAPTCHA)

## 5. Production settings (do before Docker/AWS)

- [ ] Add `gunicorn` and `whitenoise` (static files) to `requirements.txt`
- [ ] `SECURE_SSL_REDIRECT`, `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`, `SECURE_HSTS_SECONDS`, `SECURE_PROXY_SSL_HEADER`
- [ ] Logging config, plus admin error emails or Sentry
- [ ] Move `/admin/` to a less obvious URL
- [ ] Remove `venv/`, `staticfiles/`, `__pycache__` and `.DS_Store` from git if tracked; confirm `.env` is ignored

## 6. Docker

- [ ] `Dockerfile` (python:3.12-slim, install requirements, `collectstatic`, run gunicorn)
- [ ] `.dockerignore` (venv, .env, .git, staticfiles, media)
- [ ] `docker-compose.yml`: `web` + `db` (postgres:18) + volume for the database and media
- [ ] Entrypoint that runs `migrate` before starting
- [ ] Test locally with `docker compose up` and DEBUG off

## 7. AWS

- [ ] Choose hosting: App Runner / Elastic Beanstalk / ECS Fargate (container) or Lightsail (cheapest, simplest)
- [ ] RDS PostgreSQL for the database
- [ ] S3 (+ CloudFront) for uploaded media, via `django-storages`
- [ ] Keep secrets in Secrets Manager or SSM Parameter Store, not in `.env`
- [ ] Route 53 DNS + ACM HTTPS certificate for the domain
- [ ] Backups (RDS automated snapshots) and a billing alert
- [ ] Optional: GitHub Actions to run tests and deploy on push
