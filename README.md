# MediCore Hospital Management System

A Django project for managing doctors, patients, and appointments. It includes account registration and sign-in, profile updates, password changes, and a responsive interface.

## Requirements

- Python 3.10 or newer
- Dependencies listed in `requirements.txt`

## Run locally

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
cd HMS
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. Create an account at `/auth/signup/` and sign in to access the management pages. The local SQLite database is created by migrations and is intentionally excluded from Git.

## Configuration

For local development, Django uses development defaults. For deployment, set environment variables before starting the application:

- `DJANGO_DEBUG=False`
- `DJANGO_SECRET_KEY` to a unique, private key
- `DJANGO_ALLOWED_HOSTS` to a comma-separated list of hostnames

The project enables HTTPS redirects and secure session/CSRF cookies when `DJANGO_DEBUG` is false. Configure HTTPS at the host before deploying.

## Project layout

- `HMS/hospital/`: doctor, patient, and appointment models, forms, views, URLs, and templates
- `HMS/authen/`: account signup, sign-in, profile, and password management
- `HMS/HMS/`: Django settings and project-level URL configuration
- `HMS/templates/` and `HMS/static/`: shared page layout and styles

This project is a learning/demo application. Do not use it to store real patient information without a proper security, privacy, and operational review.
