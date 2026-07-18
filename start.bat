@echo off
echo Starting Vibely Development Server...
call venv\Scripts\activate
python manage.py runserver
pause