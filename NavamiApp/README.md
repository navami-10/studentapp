# StudentNav - Student Management System

A production-ready Student Management System built with Django, MySQL, and Bootstrap 5.

## Tech Stack
- **Backend:** Django 5.0+
- **Database:** MySQL (Primary), MongoDB (Demo/Secondary)
- **Frontend:** Bootstrap 5, FontAwesome 6

## Prerequisites
- Python 3.10+
- MySQL Server (User: `root`, Password: `Neelambari10`)
- MongoDB (Optional, for demo script)

## Setup Instructions

1.  **Run the Setup Script:**
    Double-click `setup.bat` or run it from the terminal:
    ```bash
    setup.bat
    ```
    This will:
    - Install Python dependencies (`requirements.txt`).
    - Create the MySQL database `studentnav_db`.
    - Run migrations.
    - Seed the database with 50 students and achievements.
    - Create a superuser (`admin` / `admin`).

2.  **Start the Server:**
    ```bash
    python manage.py runserver
    ```
    Access the application at `http://127.0.0.1:8000`.

## Features
- **Dashboard:** Overview of students and achievements.
- **Students:** CRUD operations with search and pagination.
- **Achievements:** Add achievements with proof (image upload).
- **Moderation:** Approve/Reject achievements (Login required).
- **Authentication:** Public view, Restricted edit access.

## Standalone Scripts
- **MySQL Menu CRUD:** `python mysql_menu_crud.py`
- **MongoDB Menu CRUD:** `python mongodb_menu_crud.py` (Requires MongoDB running locally)

## Credentials
- **Admin User:** `admin`
- **Password:** `admin`
- **MySQL Root Password:** `Neelambari10`
