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

The current version was developed as an individual project for the Django Advanced course at SoftUni. It demonstrates the practical application of Django, Django REST Framework, authentication, permissions, asynchronous processing, automated testing and modular application architecture. It follows the project requirements and uses the Django topics covered in the course. The current features are:

- User registration, login and logout
- Public seasonal job offers and saved offers
- Community posts and comments
- Optional photos on community posts
- Personal income and expense records
- Personal trip plans
- Public, read-only JSON API for active job offers
- Participant and moderator groups with different permissions
- A welcome email sent through a background task after registration

The wider product concept above describes the future direction. Features such as chat, events, travel bookings and live location are not part of the current exam scope.

## Applications

- `accounts` handles user accounts and registration.
- `budget` handles income and expense records.
- `community` handles posts and comments.
- `groups` creates the participant and moderator groups.
- `jobs` handles job offers, saved offers and the API.
- `profiles` handles participant profile pages, profile updates and user-related content.
- `trips` handles personal trip plans.

## Requirements

- Python 3.9 or newer
- Django 4.2.30
- Django REST Framework 3.16.1
- Celery 5.6.3 with Redis
- Redis 7

## Running tests:
Run the automated test suite with:

``python manage.py test``

The project includes 15 automated tests covering job listings, API endpoints, saved offers, user registration, community posts and access permissions.

## Local setup

Create a virtual environment, install the packages and prepare the environment file:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp -n .env.example .env
```

Open `.env` and replace the example `SECRET_KEY` with a private value. Load the variables in the terminal:

```bash
set -a
source .env
set +a
```

Set up the database and create an admin account:

```bash
python manage.py migrate
python manage.py createsuperuser
```

Start Redis:

```bash
docker compose up -d redis
```

In one terminal, load `.env` and start the Celery worker:

```bash
set -a
source .env
set +a
celery -A config worker -l INFO
```

In a second terminal, load `.env` and start the site:

```bash
set -a
source .env
set +a
python manage.py runserver
```

The registration email is printed in the worker terminal during local development.

The site runs at `http://127.0.0.1:8000/`. The Django admin is at `http://127.0.0.1:8000/admin/`.

## API

- `GET /api/jobs/` returns active job offers.
- `GET /api/jobs/<id>/` returns one active job offer.

Both endpoints are public and return JSON.

## Deployment configuration

Set `SECRET_KEY`, `DEBUG` and `ALLOWED_HOSTS` in the hosting platform's environment settings. Use `DEBUG=False` and add the deployed domain to `ALLOWED_HOSTS`. Install the packages from `requirements.txt` and run `python manage.py migrate` as part of deployment.
