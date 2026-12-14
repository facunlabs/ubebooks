# UbeBooks

[![CI](https://github.com/facunlabs/ubebooks/actions/workflows/ci.yml/badge.svg)](https://github.com/facunlabs/ubebooks/actions/workflows/ci.yml)

Bookkeeping and tax web app for self-employed Filipinos registered with the BIR
under the 8% income tax option.

> **Alpha:** UbeBooks is under active development. Expect breaking changes, and double-check
> computed figures before filing with the BIR.

## Features

- **Income and expenses**: record income (or import it) and expenses, with customers, suppliers,
  banks, bank accounts and payment methods.
- **Invoicing**: create and issue invoices, download them as PDFs, mark them paid.
- **Books of accounts**: Cash Receipts Journal and Cash Disbursements Journal, exportable as PDF.
- **Tax forecasting**: income tax due per quarter using the 8%-of-gross-receipts computation.
- **BIR Form 1701Q and 1701A**: the values to enter for each quarterly and annual income tax return.

<!-- TODO: add a dashboard screenshot here (e.g. docs/screenshot.png). -->

## Tech stack

Django 5, PostgreSQL, Celery + Valkey (Redis), HTMX, Alpine.js, Tailwind v4 + daisyUI,
django-components, WeasyPrint (PDFs), Docker, uv and Bun.

## Running it locally

### Requirements

- [Docker](https://docs.docker.com/get-docker/) with Docker Compose
- [Bun](https://bun.sh/) (builds the CSS)

### 1. Get the code and build the CSS

```
git clone https://github.com/facunlabs/ubebooks.git
cd ubebooks
bun install
bun run dev:css      # leave running: watches templates and rebuilds static/css/styles.css
```

### 2. Start the app

In a second terminal:

```
docker compose up --watch
```

This starts Django, a Celery worker, PostgreSQL and Valkey. Migrations run on startup.
Open http://localhost:8888.

Seed the example payment methods so the dropdowns aren't empty (safe to re-run):

```
docker compose exec django python manage.py seed_payment_methods
```

The default settings in `.envs/.dev/` work as-is for local use.

### 3. Create an account

Either sign up at http://localhost:8888/signup/ (in dev, the email verification link is printed in
the `django` container logs: `docker compose logs django`), or create an admin user:

```
docker compose exec django python manage.py createsuperuser
```

Then set up your business under **Business** in the dashboard before adding income or invoices.

## Configuration

Settings are read from environment variables (see `.envs/.dev/` and `config/settings/base.py`).
The most useful ones:

| Variable | Default | Description |
|---|---|---|
| `DJANGO_SECRET_KEY` | | Required outside local dev |
| `DJANGO_DEBUG` | `False` | |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1` | |
| `POSTGRES_*` | dev values | Database connection |
| `CELERY_BROKER`, `CACHE_LOCATION` | `redis://valkey:6379/...` | Valkey/Redis URLs |
| `USE_R2` | `False` | Store invoice PDFs in an S3-compatible bucket (`R2_*` variables) instead of local disk |

## Development

### Common commands

```
docker compose exec django python manage.py makemigrations
docker compose exec django python manage.py migrate
docker compose restart                              # restart the app
docker compose build && docker compose up --watch   # after changing Python or JS dependencies
```

### Tests

pytest + pytest-django + factory-boy, against PostgreSQL (so money/Decimal behaviour matches
production), using `config/settings/test.py`:

```
docker compose exec django pytest
docker compose exec django pytest --create-db   # after changing migrations
docker compose exec django pytest -n auto       # in parallel
docker compose exec django sh -c "coverage run -m pytest && coverage report"
```

### Frontend

- `bun run dev:css`: watch and rebuild the CSS
- `bun run build`: minified CSS + JS for production

Compiled CSS and JS (`static/css/styles.css`, `static/js/`) are not committed.

### CI

Every pull request and push to `main` runs ruff, djlint and the test suite
(`.github/workflows/ci.yml`).

### Linting

[pre-commit](https://pre-commit.com/) runs ruff, djlint and other checks (needs [uv](https://docs.astral.sh/uv/) on your machine):

```
uv run pre-commit install
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). To report a security issue, see [SECURITY.md](SECURITY.md).

## License

UbeBooks is licensed under the [Functional Source License, Version 1.1, MIT Future License](LICENSE.md)
(FSL-1.1-MIT). You can use, modify and self-host it for any purpose except offering a competing
commercial product or service. Each release becomes available under the MIT license two years
after it is published. The license does not grant rights in the UbeBooks name or branding.
