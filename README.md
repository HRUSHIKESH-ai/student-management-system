# Student Management System

A Django web app to manage student records, with login and search.

## Features
- Secure login and logout
- Add, view, edit and delete students
- Search by name, roll number or course
- Form validation (unique roll number and email, 10-digit phone)

## Tech Stack
Python, Django, SQLite, HTML, CSS

## Run Locally
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver
