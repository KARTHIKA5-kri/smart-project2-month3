# Smart Expense Tracker using Django

A simple Django web application for tracking personal expenses.

## Features
- User registration, login and logout
- Add, edit and delete expenses
- Automatic category prediction using description keywords
- Today / This Week / This Month filters
- Dashboard with category and monthly charts
- CSV and PDF report download
- User-specific data isolation
- SQLite database

## Run
1. Create a virtual environment:
   `python -m venv venv`
2. Activate it.
3. Install packages:
   `pip install -r requirements.txt`
4. Run migrations:
   `python manage.py migrate`
5. Create an admin user if required:
   `python manage.py createsuperuser`
6. Start the server:
   `python manage.py runserver`
7. Open `http://127.0.0.1:8000/`

## Default categories
Food, Travel, Shopping, Bills, Health, Education, Entertainment, Other.

## Notes
The category predictor uses simple keyword matching. It can later be replaced with an NLP/ML model.
