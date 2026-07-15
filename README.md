# Premier Institute of Nursing & Contemporary Sciences

Django 5 + Tailwind CSS (CDN) institute website and lightweight management system.

## Setup

```bash
python -m venv venv
source venv/bin/activate          # venv\Scripts\activate on Windows
pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser  # create your first Admin account, then set role=ADMIN in /admin/
python manage.py runserver
```

Visit:
- Public site: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/
- Login (student/teacher/admin): http://127.0.0.1:8000/accounts/login/

## Creating role-based accounts

1. Run `createsuperuser` to get into `/admin/`.
2. In `/admin/`, open that user and set **role = Admin** (superusers default to role=Student otherwise).
3. Create Teacher/Student users in `/admin/` under **Users**, set their `role`, then create a matching
   `TeacherProfile` / `StudentProfile` linked to that user (OneToOne).

## Project layout

- `config/` — settings, root urls
- `accounts/` — custom User model, auth, role mixins, dashboard landing views
- `website/` — public Home/About/Facilities/Contact + ContactMessage
- `courses/` — Course model + public course pages
- `admissions/` — Admission model + public apply form
- `teachers/` / `students/` — profiles + role dashboards (profile, students list, notices)
- `attendance/` — dedicated app; bulk attendance marking for teachers, viewing for students
- `gallery/`, `notices/` — public content
- `results/` — stub app reserved for future use (no models/views yet)
- `templates/` — `components/` (navbar, footer, sidebar, hero, alerts, pagination),
  `website/`, `courses/`, `admissions/`, `gallery/`, `notices/`, `dashboards/{admin,teacher,student}/`,
  `registration/login.html`, all extending `base.html` (public) or `dashboards/dashboard_base.html` (dashboards)

## Notes

- Tailwind CSS is loaded via CDN (`cdn.tailwindcss.com`) with a small inline config for the brand
  palette (`navy`, `gold`) and fonts (Fraunces + Public Sans). For a production build, swap this for
  the Tailwind CLI/PostCSS pipeline compiling `static/css/input.css` → `static/css/output.css`.
- SQLite is used per the PRD; swap `DATABASES` in `config/settings.py` for Postgres/MySQL in production.
- Set `DEBUG = False` and a real `SECRET_KEY` (env var) before deploying.
