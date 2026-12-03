# BrigadaUSA

BrigadaUSA is a Work and Travel USA app for students who want to find work, plan trips, manage their money and stay connected with other participants.

The idea comes from my own experience of taking part in the Work and Travel USA program for two summers. I wanted to bring together the things students need before leaving, while they are in the United States and after the work season ends.

## Full product concept

The long-term idea is to build one place for the whole Work and Travel experience.

- **Work:** browse seasonal job offers, search by position or location, and save interesting offers.
- **Budget:** record income, tips, bonuses and expenses to keep track of money during the season.
- **Travel:** plan trips, save destinations, and browse places and cruises. Trip plans can include dates and travel notes.
- **Community:** join groups based on a destination or employer, share posts and photos, comment, and take part in events.
- **Profiles and friends:** keep a personal profile, follow other participants, and keep saved trips and social links together.
- **Stay connected:** chat with other participants and, when a user chooses to share it, see friends' live locations on a map.

The community is intended for students who are preparing for the program, living and working in the United States, or sharing advice after returning home.

## Current SoftUni project scope

The current version is being built step by step for the Django Advanced project. It follows the project requirements and uses the Django topics covered in the course. The current features are:

- User registration, login and logout
- Public seasonal job offers and saved offers
- Community posts and comments
- Optional photos on community posts
- Personal income and expense records
- Personal trip plans
- Public, read-only JSON API for active job offers
- Participant and moderator groups with different permissions
- A welcome email sent through a background task after registration
- Public participant profiles with editable display names

The wider product concept above describes the future direction. Features such as chat, events, travel bookings and live location are not part of the current exam scope.

## Applications

- `accounts` handles user accounts and registration.
- `budget` handles income and expense records.
- `community` handles posts and comments.
- `groups` creates the participant and moderator groups.
- `jobs` handles job offers, saved offers and the API.
- `profiles` displays participant profiles and allows users to edit their display name.
- `trips` handles personal trip plans.

## Requirements

- Python 3.12 or newer
- Django 6.1.4
- Django REST Framework 3.18.3
- Celery 5.6.3 with Redis
- python-dotenv 1.2.1
- Redis 7

## Local setup

Install Python 3.12 or newer first. From the project folder, create a virtual environment, install the packages and prepare the environment file:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp -n .env.example .env
```

If `.venv` already exists and was created with an older Python version, remove it and create it again with Python 3.12. Open `.env` and replace the example `SECRET_KEY` with a private value. Django loads the values from `.env` when the project starts.

Set up the database and create an admin account:

```bash
python manage.py migrate
python manage.py createsuperuser
```

Start Redis:

```bash
docker compose up -d redis
```

In one terminal, start the Celery worker:

```bash
celery -A config worker -l INFO
```

In a second terminal, start the site:

```bash
python manage.py runserver
```

The registration email is printed in the worker terminal during local development.

The site runs at `http://127.0.0.1:8000/`. The Django admin is at `http://127.0.0.1:8000/admin/`.

## Tests

Run the project tests from the project folder with the virtual environment active:

```bash
python manage.py test
```

## API

- `GET /api/jobs/` returns active job offers.
- `GET /api/jobs/<id>/` returns one active job offer.

Both endpoints are public and return JSON.

## Deployment configuration

Set `SECRET_KEY`, `DEBUG` and `ALLOWED_HOSTS` in the hosting platform's environment settings. Use `DEBUG=False` and add the deployed domain to `ALLOWED_HOSTS`. Install the packages from `requirements.txt` and run `python manage.py migrate` as part of deployment.
