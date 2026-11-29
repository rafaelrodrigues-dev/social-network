# Social Network

Social networking platform built with Django and PostgreSQL for sharing content, interacting with users, customizing profiles, and receiving notifications.

[Visit the application](https://social-network-vp6q.onrender.com/)

## Table of Contents

- [Features](#features)
- [Technologies](#technologies)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Docker Setup](#docker-setup)
- [Local Setup](#local-setup)
- [Environment Variables](#environment-variables)
- [Tests](#tests)
- [Deploy](#deploy)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

## Features

- User registration and username/password authentication
- Social login with Google and GitHub
- Global feed and feed for followed users
- Creating posts with text and images
- Likes, comments, and saved posts
- Profiles with pictures, cover images, biographies, and followers
- Searching for users and posts
- Interaction notifications and read status
- Interface translated into Brazilian Portuguese and English
- Django administration panel
- PWA support with a service worker and installation icons

## Technologies

- **Backend:** Python 3.13 and Django
- **Database:** PostgreSQL 17
- **Frontend:** Django Templates, HTML, CSS, and JavaScript
- **Authentication:** django-allauth
- **Production images:** S3-compatible storage, such as Supabase Storage
- **Static files:** WhiteNoise
- **Application server:** Gunicorn
- **Containerization:** Docker and Docker Compose
- **Testing:** Pytest and pytest-django

## Architecture

The project uses a modular architecture based on Django applications:

| Application | Responsibility |
| --- | --- |
| `publications` | Posts, comments, likes, and saved items |
| `authors` | Users, registration, authentication, and settings |
| `profiles` | Profiles, biographies, images, and followers |
| `search` | Text search for posts and users |
| `notifications` | Activity notifications |

Static files are served by WhiteNoise. In production, media files are stored in an S3-compatible service.

## Prerequisites

### With Docker

- Docker
- Docker Compose

### Without Docker

- Python 3.13 or later
- PostgreSQL
- Pip

## Docker Setup

1. Create the environment file:

```bash
cp dotenv_files/.env-example dotenv_files/.env
```

2. Update the credentials in `dotenv_files/.env`.

3. Start the services:

```bash
docker compose up --build
```

4. Open:

- Application: http://localhost:8000
- Django Admin: http://localhost:8000/admin

To run in the background:

```bash
docker compose up -d --build
```

To view the logs:

```bash
docker compose logs -f web
```

To stop the containers:

```bash
docker compose down
```

The container waits for PostgreSQL to start, collects the static files, and applies migrations before starting the development server.

## Local Setup

1. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install the project and its development dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

3. Configure PostgreSQL and the environment file.

4. Apply migrations:

```bash
cd app
python manage.py migrate
```

5. Create an administrator account:

```bash
python manage.py createsuperuser
```

6. Start the server:

```bash
python manage.py runserver
```

## Environment Variables

Use `dotenv_files/.env-example` as a reference. The main configuration groups are:

| Variable | Description |
| --- | --- |
| `SECRET_KEY` | Django cryptographic key |
| `DEBUG` | `1` for development and `0` for production |
| `ALLOWED_HOSTS` | Comma-separated list of allowed hosts |
| `CSRF_TRUSTED_ORIGINS` | Trusted origins for CSRF requests |
| `PER_PAGE` | Number of posts per page |
| `POSTGRES_*` | PostgreSQL connection settings |
| `SUPABASE_*` | S3-compatible storage credentials |
| `GOOGLE_CLIENT_*` | Google OAuth credentials |
| `GITHUB_CLIENT_*` | GitHub OAuth credentials |

With Docker, set `POSTGRES_HOST=db` and `POSTGRES_PORT=5432`. Keep the `.env` file out of source control.

## Tests

With the environment configured, run:

```bash
cd app
pytest
```

To measure coverage:

```bash
coverage run -m pytest
coverage report
```

## Deploy

The `docker-compose.prod.yml` file starts the application using the production image and Gunicorn:

```bash
docker compose -f docker-compose.prod.yml up -d
```

Before deployment, configure `DEBUG=0`, `SECRET_KEY`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, PostgreSQL, and S3-compatible storage.

The Dockerfile provides the `development` and `production` targets. In production, the container runs Gunicorn on port `8000`.

## Project Structure

```text
.
├── app/
│   ├── authors/
│   ├── base_static/
│   ├── base_templates/
│   ├── locale/
│   ├── notifications/
│   ├── profiles/
│   ├── project/
│   ├── publications/
│   └── search/
├── dotenv_files/
├── docker-compose.yml
├── docker-compose.prod.yml
├── Dockerfile
├── entrypoint.sh
└── pyproject.toml
```

## Contributing

Contributions are welcome.

1. Fork the project.
2. Create a branch for your change:

```bash
git switch -c feature/my-feature
```

3. Implement and test the change.
4. Submit a pull request to the main branch.

Avoid including credentials, environment files, or local data in commits.

## License

This project is licensed under the [MIT License](LICENSE).
