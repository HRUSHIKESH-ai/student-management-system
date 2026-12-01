# Student Management System
Django app with login and student add, view, edit, delete and search.

## Run (in this folder)
    python -m venv venv
    venv\Scripts\activate          # Linux/Mac: source venv/bin/activate
    pip install -r requirements.txt
    python manage.py makemigrations students
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Open http://127.0.0.1:8000 and log in with the account you created.
