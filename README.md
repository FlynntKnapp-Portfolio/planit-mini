# Plan-It Mini

[![CI](https://github.com/FlynntKnapp-Portfolio/planit-mini/actions/workflows/ci.yml/badge.svg)](https://github.com/FlynntKnapp-Portfolio/planit-mini/actions/workflows/ci.yml)

Plan-It Mini is a small, focused maintenance planner for home labs and small fleets.

You’ll define assets (Pis, servers, laptops), attach maintenance templates (monthly OS patches, weekly backup verification), generate scheduled work orders, and capture completion evidence as activities.

The assets, work orders, admin and REST API are built. It is now being extended into a ticketing and fleet tracker for hardware, software and services.

---

## Project Status

**Status:** in active development.

Working today:

- Custom user model, sign-up and login.
- Asset, maintenance task, work order and activity models, with a tuned Django admin.
- REST API with filters, search, ordering and pagination.
- pytest test suite and demo data (`python manage.py seed_demo_data`).

Known gaps are listed under [Planned roadmap](#planned-roadmap).

## Planned roadmap

In order:

1. Self-hosted CI/CD, deploying to a Raspberry Pi.
2. Tighter access rules for workspaces and the API.
3. Tickets for any maintenance or development work.
4. Richer device records, software versions per device, and services.
5. Recurring maintenance that creates its own tickets.
6. A dashboard and phone-friendly pages.

## Tech Stack

- **Python 3.14**, **Django 6.1**, Django REST Framework
- **PostgreSQL 17** in Docker; SQLite for quick local runs
- **Django-Q2** for background jobs (stored in the database, no Redis needed)
- **Gunicorn** and **WhiteNoise**, behind Traefik for HTTPS
- **Tailwind CSS**, **uv**, **ruff**, **pytest**, **Docker Compose**, **just**

The project layout comes from [django-startproject](https://github.com/jefftriplett/django-startproject) by Jeff Triplett (BSD 3-Clause, see `licenses/`).

## Project Structure

```text
accounts/    Custom user model, sign-up and login
api/         REST API: serializers, views, permissions
assets/      Devices, form factors, operating systems, applications, projects
base/        Shared helpers and abstract models
config/      Settings, URLs, health and version pages
core/        Workspaces, memberships and demo data
work/        Maintenance tasks, work orders and activities
frontend/    Icons and built CSS
tailwind/    CSS source
templates/   Shared pages
```

## Run it without Docker

Needs only [uv](https://docs.astral.sh/uv/), which also installs Python 3.14. Uses a local SQLite file.

```bash
uv sync
uv run manage.py migrate
uv run manage.py seed_demo_data
DJANGO_DEBUG=true uv run manage.py runserver
```

Then open <http://localhost:8000/>. The demo users are `tiny`, `alice` and `bob`, with the password `devpassword`. Never load demo data on a real server.

## Run it with Docker

Closest to the real thing: Postgres, web server, background worker and Tailwind.

```bash
cp .env-dist .env
docker compose build
docker compose up --detach
docker compose run --rm utility uv run -m manage seed_demo_data
```

With [just](https://just.systems/) installed, `just` lists shortcuts for all of these.

## Tests and lint

```bash
uv run pytest
uv run pytest --cov
uv run ruff check .
uv run ruff format .
```

Every push also runs these on GitHub, checks packages for known security problems, and builds and starts the Docker image on ARM.

## Run it on a server

`compose.prod.yml` adds the server setup: debug off, secure cookies, Gunicorn, automatic restarts and Traefik labels. It needs Docker Compose 2.24.4 or newer and a Traefik on the same host with an external Docker network called `edge`.

Put this in `.env` next to `compose.yml`, with your own values:

```text
COMPOSE_FILE=compose.yml:compose.prod.yml
COMPOSE_PROJECT_NAME=planit-staging
TRAEFIK_HOST=staging.planit.pit
SECRET_KEY=<a long random value>
```

`docker compose build` then `docker compose up --detach` starts it. Migrations run on every start.

| Address | What |
| --- | --- |
| `/` | Home |
| `/admin/` | Admin |
| `/api/` | REST API, see [`docs/API.md`](./docs/API.md) |
| `/health/` | `200` when the site and database work |
| `/version.txt` | Running version |

## Settings

All optional, except the four server values above.

| Name | Default | What |
| --- | --- | --- |
| `DATABASE_URL` | local SQLite file | Database. Compose sets it to its own Postgres |
| `DJANGO_DEBUG` | `false` | Debug mode. Never on a server |
| `WEB_PORT` | `8000` | Port for local Docker use |
| `EMAIL_URL` | none | Mail server, needed for password reset emails |
| `CACHE_URL` | in memory | Cache |
| `SENTRY_DSN` | off | Error reporting |

---

## License

This project is licensed under the **GNU GPL-3.0** license.
See the [`LICENSE`](./LICENSE) file for details.
