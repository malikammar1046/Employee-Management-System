# AmigosEMS
Employee Management System
## Overview

AmigosEMS is a Django-based Employee Management System built to help organizations manage core HR operations from a single web application. The project combines employee records, attendance tracking, payroll processing, announcements, and burnout risk prediction in one dashboard-driven interface.

The application is intended for HR staff, administrators, and managers who need a simple internal portal for maintaining employee information and monitoring day-to-day workforce operations.

## Features

- User authentication with sign up, login, and logout
- Dashboard with summary statistics for employees and departments
- Employee management with create, read, update, and delete operations
- Attendance tracking with status records for employees
- Payroll generation and salary calculation based on attendance records
- Announcement listing with image uploads
- Burnout risk prediction using a pre-trained machine learning model
- Django admin interface for managing application data
- Responsive UI built with Django templates, Bootstrap styling, and custom CSS
- Form validation and user feedback messages

## Technology Stack

| Category | Technologies |
| --- | --- |
| Backend | Python, Django |
| Database | SQLite |
| Frontend | HTML, CSS, Bootstrap, Django templates |
| Machine Learning | pandas, scikit-learn |
| Media Handling | Pillow |

## Project Structure

```text
ems_project/
├── accounts/                # Authentication views and URLs
├── announcements/           # Announcement model, views, and templates
├── attendance/              # Attendance model, views, and templates
├── employees/               # Employee management app
├── Machine_Learning/        # Burnout prediction form and model assets
├── payroll/                 # Payroll logic, forms, and templates
├── media/                   # Uploaded announcement images
├── static/                  # Static CSS and JS assets
├── templates/               # Shared base template
├── db.sqlite3               # SQLite database
├── manage.py                # Django management entry point
└── requirements.txt         # Project dependencies
```

## Architecture

The project is organized as a collection of Django apps, each responsible for a distinct business area:

- The employees app manages employee records, the main dashboard, and related pages.
- The attendance app handles attendance entries and status tracking.
- The payroll app calculates payroll amounts using attendance data.
- The announcements app manages company announcements and uploaded images.
- The Machine_Learning app provides a burnout prediction form backed by a trained model.
- The accounts app handles user authentication and account creation.

URL routing is split across the app-level URL configurations and included from the project-level URL configuration. Views process requests, interact with models, and render templates. Templates extend a shared base layout and use Bootstrap-inspired styling from the static files.

## Database

The project uses SQLite as its default database engine.

Major models include:

- Employee: stores employee profile information such as name, email, department, designation, salary, and active status
- BurnoutAssessment: stores burnout-related assessment data linked to an employee
- Attendance: stores per-employee attendance records for specific dates
- Payroll: stores generated payroll records for employees by month and year
- Announcement: stores active company announcements with an image and creator reference

Relationships:

- Employee is linked to Django's built-in User model through a one-to-one relationship
- BurnoutAssessment belongs to an Employee
- Attendance belongs to an Employee
- Payroll belongs to an Employee
- Announcement belongs to a Django User

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
cd ems_project
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Apply database migrations:

```bash
python manage.py migrate
```

5. Create a superuser (optional, for accessing the Django admin):

```bash
python manage.py createsuperuser
```

6. Start the development server:

```bash
python manage.py runserver
```

The application will be available at http://127.0.0.1:8000/.

## Configuration

The project currently uses default Django settings with no separate environment variable configuration.

Important configuration points:

- The secret key is defined directly in settings.py
- DEBUG is enabled by default
- Static files are served from the static directory
- Media files are stored in the media directory for uploaded announcement images

For production use, the secret key and debug settings should be moved to environment variables.

## Usage

After starting the server:

- Open the home page to access the application
- Create an account or log in
- Use the dashboard to review employee statistics
- Add and manage employee records
- Record attendance
- Generate payroll entries
- View announcements
- Use the burnout prediction form to evaluate burnout risk
- Access the Django admin panel at /admin for data management

## Screens

The templates in the project expose the following pages:

- Login
- Sign Up
- Dashboard
- Employee List
- Add Employee
- Edit Employee
- Delete Employee Confirmation
- Attendance List
- Add Attendance
- Payroll List
- Generate Payroll
- Announcements
- Burnout Prediction
- Django Admin

## Dependencies

The project dependencies are listed in requirements.txt.

## Future Improvements

Possible next steps for the project include:

- Adding role-based permissions and finer access control
- Implementing search, filtering, and pagination for large datasets
- Adding test coverage for the core workflows
- Improving payroll and attendance reporting
- Replacing SQLite with PostgreSQL for production readiness
- Expanding the machine learning workflow with a proper training pipeline and persisted model management

## Author

**Author**

Ammar Arshad
