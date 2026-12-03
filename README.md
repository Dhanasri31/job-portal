# Online Job Portal

A job portal web app built with Django 5.2 and MySQL.

## Features
- User registration, login, logout
- Post a job
- Job list and search (title, company, location)
- Apply for jobs
- My Applications page
- Admin panel

## Tech Stack
Python 3.11, Django 5.2, MySQL 8.4, HTML/CSS

## Setup
1. Clone the repo
2. Create and activate a virtual environment
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and fill in your MySQL password and secret key
5. Create a database named `job_portal` in MySQL
6. `python manage.py migrate`
7. `python manage.py createsuperuser`
8. `python manage.py runserver`

## Author
Dhanasri
