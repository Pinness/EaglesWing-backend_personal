# Eagle's Wings Empowerment API

Backend API foundation for the Eagle's Wings Bridge NGO website, built with FastAPI, SQLAlchemy and PostgreSQL.

## What it does

This repository currently contains the backend foundation:

- A FastAPI application with a health check endpoint.
- Environment-based database configuration.
- A SQLAlchemy declarative base with reusable ID and timestamp mixins.
- Initial `media`, `site_settings`, and `admin_users` models.
- An Alembic baseline migration.

The API endpoints for donations, volunteers, contact messages, stories, programs, administration, payments and file uploads are not built yet.

## Tech stack

- Python 3.13
- FastAPI
- SQLAlchemy 2
- psycopg 3
- Alembic
- Pydantic
- python-dotenv
- Uvicorn

Dependencies are pinned in `requirements.txt`.

## Project structure

```text
.
├── alembic/
│   ├── README
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       └── 1b758c19240e_baseline.py
├── app/
│   ├── api/
│   ├── core/
│   │   └── config.py
│   ├── crud/
│   ├── db/
│   │   ├── base.py
│   │   └── session.py
│   ├── models/
│   │   ├── admin_user.py
│   │   ├── media.py
│   │   └── site_settings.py
│   ├── schemas/
│   ├── utils/
│   ├── __init__.py
│   └── main.py
├── scripts/
│   └── check_db.py
├── .env.example
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
```

## Getting started

### Prerequisites

- Python 3.13
- PostgreSQL database
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Pinness/EaglesWing-backend_personal.git
cd EaglesWing-backend_personal
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder `DATABASE_URL` with your real PostgreSQL connection URL. Never commit the real `.env` file.

### 5. Run database migrations

```bash
alembic upgrade head
```

The current baseline migration is intentionally empty. A migration for the `media` and `site_settings` tables still needs to be created.

### 6. Start the development server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## Environment variables

| Variable | Required | Description |
|---|---|---|
| `DATABASE_URL` | Yes | PostgreSQL connection URL used by SQLAlchemy and Alembic. |
| `APP_ENV` | No | Environment label such as `development` or `production`. Defaults to `development`. |

## Admin roles

Admin accounts use one of three roles:

- `superadmin` — full access, including admin users and site settings.
- `editor` — content and submission management.
- `viewer` — read-only access.

The database rejects any other role value. Authentication and role-based API enforcement are not built yet.

## API documentation

FastAPI provides interactive documentation automatically:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

### Current endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/health` | Returns the API health status. |
| `GET` | `/docs` | Swagger UI documentation. |
| `GET` | `/redoc` | ReDoc documentation. |

## Running tests

There is no automated test suite yet.

To check that the configured database accepts connections, run:

```bash
python scripts/check_db.py
```

This script is a manual connectivity check, not an automated test.

## Status and roadmap

Not built yet:

- Admin authentication and role-based access
- Donation and donor models and endpoints
- Paystack payments and webhook verification
- Volunteer applications
- Contact message handling
- Stories and programs
- File uploads and media management endpoints
- Transactional email
- Automated tests and CI
- Alembic migrations for the current models

## Author

Happiness Adam

- GitHub: [https://github.com/Pinness](https://github.com/Pinness)
