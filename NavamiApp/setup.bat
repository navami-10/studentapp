@echo off
echo ==========================================
echo StudentNav Setup Script
echo ==========================================

echo Installing dependencies...
pip install -r requirements.txt

echo Creating Database...
python create_db.py
if %errorlevel% neq 0 (
    echo Failed to create database. Please check MySQL credentials.
    pause
    exit /b %errorlevel%
)

echo Making migrations...
python manage.py makemigrations students
python manage.py migrate

echo Seeding data...
python manage.py seed_data

echo ==========================================
echo Setup Complete!
echo You can now run the server using: python manage.py runserver
echo Admin User: admin / admin
echo ==========================================
pause
