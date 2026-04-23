# AUPP Connect — Django Edition

A simple **Django + SQLite** social network for AUPP students.
Built with **Python, HTML, and CSS only** — no JavaScript frameworks.

## Features
- Signup / Login restricted to `@aupp.edu.kh` emails
- Create text + image posts
- Like / unlike posts
- Comments with nested replies
- User profiles with avatar + bio

## How to run

### 1. Install Python 3.10+
Download from https://python.org

### 2. Create a virtual environment
```bash
cd aupp_connect
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac / Linux:
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create the database
```bash
python manage.py migrate
```

### 5. (Optional) Create an admin user
```bash
python manage.py createsuperuser
```

### 6. Run the server
```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000** in your browser. ✅

## Project structure (only ~10 files YOU wrote)

```
aupp_connect/
├── manage.py                  ← Django command-line tool
├── requirements.txt           ← Python packages (Django + Pillow)
├── aupp_connect/
│   ├── settings.py            ← Project config (database, apps)
│   └── urls.py                ← Root URL routing
└── feed/                      ← Main app
    ├── models.py              ← Database tables (Profile, Post, Like, Comment)
    ├── views.py               ← Page logic
    ├── forms.py               ← Signup, post, comment forms
    ├── urls.py                ← Page URLs
    ├── signals.py             ← Auto-create profile on signup
    └── templates/feed/        ← HTML pages
```

## Database tables
- **User** (built-in Django) — email + password
- **Profile** — display name, bio, avatar
- **Post** — content, optional image
- **Like** — one row per (user, post)
- **Comment** — supports nested replies via `parent` field

## Tech stack
- **Backend:** Django 5
- **Database:** SQLite
- **Frontend:** HTML5 + CSS3 (no JavaScript framework)
- **Images:** Pillow
