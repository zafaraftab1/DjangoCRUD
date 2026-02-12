# CRUD Application (Django)

Simple Django CRUD project for managing student records.

## Tech Stack
- Python 3.12
- Django 5.1.x
- MySQL (via `PyMySQL`)

## Features
- List all students
- Add a student
- Update a student
- Delete student entries (single/bulk flow in UI)
- Basic static pages (`signup`, `contact`)

## Project Structure
- `manage.py` - Django management entrypoint
- `crud_application1/` - Project settings and root URLs
- `crud_app/` - App with models, forms, views, and app URLs
- `templates/test/` - HTML templates
- `static/css/` - Stylesheets

## Data Model
`crud_app.models.student`
- `name` (CharField)
- `father_name` (CharField)
- `roll` (CharField)
- `department` (CharField)
- `city` (CharField)

Constraints:
- Ordered by `name`
- Unique together: (`name`, `roll`)

## Prerequisites
1. Python 3.12+
2. MySQL running on `127.0.0.1:3306`
3. A MySQL database named `crud`
4. Virtual environment (recommended)

## Setup
From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install django pymysql
```

Create DB (if needed):

```sql
CREATE DATABASE crud;
```

Update database credentials in `crud_application1/settings.py` if your local MySQL user/password is different.

## Run the Project
```bash
source .venv/bin/activate
python manage.py migrate
python manage.py runserver
```

Open:
- `http://127.0.0.1:8000/`

## Main Routes
- `/` - Home (student list)
- `/add-student/` - Add student
- `/update-student/<id>/` - Update student
- `/delete-student/<id>/` - Delete page
- `/bulk-delete-student/` - Bulk delete endpoint
- `/signup/` - Signup page
- `/contact/` - Contact page
- `/admin/` - Django admin

## Common Commands
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 0.0.0.0:8000
```

## Notes
- Current settings are development-oriented (`DEBUG=True`).
- Do not commit real database passwords or secret keys in production.
- If migrations fail due to MySQL auth/plugin issues, verify your MySQL user permissions and password in `crud_application1/settings.py`.
