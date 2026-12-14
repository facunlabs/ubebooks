See @README for project overview and tech stack.

## Architecture
- `config/` — project config: settings, `celery.py`, `wsgi.py`, `asgi.py`, root `urls.py`. Never put a django app here.
- `apps/` — django apps. `apps/core/` holds shared, non-app code (`base.py` for `BaseModel`/`BaseForm`/`BaseModelForm`, `helper.py` for misc utils).
- `components/` — django-components (https://github.com/django-components/django-components)
- `templates/` — folders inside mirrors app folders inside `apps/`

Rules:
- New django apps goes through `apps/`
- Project-level config (settings, celery, wsgi/asgi, root urlconf) goes through `config/`, never `apps/`

## Commands guide

### Docker (Dev mode)
- Use `exec`, never `run --rm`.
- Prefix all Django management commands with: `docker compose -f docker-compose.dev.yml exec django python manage.py <command>`
- Never run `docker compose up`. Ask the user (if needed) to start it in their own terminal.
