
# Credit Approval & Loan Management System

##  Important Requirement

**The entire application and all its dependencies like database, Redis, and worker services are fully dockerized and run using a single Docker Compose command as required.**

The complete system can be started with:

    docker compose up --build

This single command builds and runs:
- Django backend
- PostgreSQL database
- Redis server
- Celery worker
- Automatic migrations
- Frontend interface

---

# Quick Start (Docker - Recommended)

## Prerequisites

- Install Docker Desktop
- Ensure Docker is running

Verify installation:

    docker --version
    docker compose version

---

## Environment Configuration (IMPORTANT)

This project uses environment variables for database configuration.

Create a file named:

    .env

In the project root directory.

Add the following:

    POSTGRES_DB=creditdb
    POSTGRES_USER=credituser
    POSTGRES_PASSWORD=creditpass
    POSTGRES_HOST=db
    POSTGRES_PORT=5432
    DJANGO_SECRET_KEY=your_secret_key_here
    DEBUG=True

------------------------------------------------------------

## 3. Where To Change Database Credentials

### A) Change in `.env` file:

    POSTGRES_DB=your_db_name
    POSTGRES_USER=your_user
    POSTGRES_PASSWORD=your_password

### B) Ensure docker-compose.yml references env file:
(3 times)
Inside docker-compose.yml: 
 
    environment:
      POSTGRES_DB: creditdb
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
      POSTGRES_HOST: db
    

### C) Django reads values from environment in:

    credit_system/settings.py

Example:

    import os

    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': os.environ.get('POSTGRES_DB'),
            'USER': os.environ.get('POSTGRES_USER'),
            'PASSWORD': os.environ.get('POSTGRES_PASSWORD'),
            'HOST': os.environ.get('POSTGRES_HOST'),
            'PORT': os.environ.get('POSTGRES_PORT'),
        }
    }

## ▶Run the Entire Application

From the project root directory:

    docker compose up --build

This will:
- Build containers
- Start PostgreSQL
- Start Redis
- Apply migrations automatically
- Start Django server
- Start Celery worker

---

## Access Application

Open browser:

    http://localhost:8000

---

## Stop Application

    docker compose down

To remove database volume completely:

    docker compose down -v

---

# Architecture Overview

Browser  
   ↓  
Django (Web API)  
   ↓  
PostgreSQL (Database)  

Django  
   ↓  
Redis (Broker)  
   ↓  
Celery (Worker)  

---

# Tech Stack

- Python 3.12
- Django 6
- Django REST Framework
- PostgreSQL 15
- Redis 7
- Celery
- Docker & Docker Compose

---

# Project Structure

    credit_system/
    │
    ├── credit_system/          # Django settings
    ├── loans/                  # Main app
    │   ├── models.py
    │   ├── views.py
    │   ├── serializers.py
    │   ├── utils.py
    │   ├── urls.py
    │   └── migrations/
    │
    ├── templates/
    │   └── index.html
    │
    ├── Dockerfile
    ├── docker-compose.yml
    ├── requirements.txt
    ├── manage.py
    └── README.md

---

# API Endpoints

POST /register/  
POST /check-eligibility/  
POST /create-loan/  
GET  /loan/<loan_id>/  
GET  /loans/<customer_id>/  
GET  /customers/  
GET  /all-loans/  

---

# Business Logic

Approved Limit Formula:

    approved_limit = round((36 × monthly_income) / 100000) × 100000

EMI Formula:

    EMI = [P × R × (1+R)^N] / [(1+R)^N − 1]

---

# Configuration

## Change Database Credentials

Edit:

docker-compose.yml

If changed, also update:

credit_system/settings.py

---

#  Optional: Run Without Docker

1. Create virtual environment:

    python3 -m venv venv
    source venv/bin/activate

2. Install dependencies:

    pip install -r requirements.txt

3. Configure DATABASES in settings.py

4. Run migrations:

    python manage.py migrate

5. Start server:

    python manage.py runserver

---

# Run Tests

Inside Docker:

    docker exec -it credit_web python manage.py test

Locally:

    python manage.py test

---

#  Assignment Highlights

✔ Fully Dockerized  
✔ Runs with single docker compose command  
✔ PostgreSQL + Redis + Celery  
✔ Automatic migrations  
✔ Clean REST architecture  
✔ Frontend included  

---

# Author

Ananthakrishnan S
ananthakrishnans075@gmail.com
---
