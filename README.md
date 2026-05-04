# Portfolio Website

A modern, visually stunning personal portfolio website built with Django and SQLite. Features a beautiful glassmorphism design, dark/light mode, and a fully functional admin dashboard.

## Features

- **Homepage**: Hero, About, Skills (animated progress bars), Projects (hover effects), Experience timeline, Contact form
- **Admin Dashboard**: Beautiful UI with charts, stats, and full CRUD for all content
- **Dark/Light Mode**: Persistent theme toggle
- **Fully Responsive**: Mobile, tablet, and desktop optimized
- **Modern UI**: Glassmorphism, smooth animations, micro-interactions

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Seed Sample Data

```bash
python manage.py seed_data
```

This creates:
- Admin user: `admin` / `admin123`
- Profile, skills, projects, and experience entries

### 4. Run the Server

```bash
python manage.py runserver
```

Visit:
- **Portfolio**: http://localhost:8000
- **Dashboard**: http://localhost:8000/dashboard/

## Project Structure

```
portofoliowebsite/
├── portofoliowebsite/      # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── portfolio/               # Public-facing portfolio app
│   ├── models.py            # Profile, Skill, Project, Experience, ContactMessage
│   ├── views.py             # Homepage, project detail, contact form
│   ├── templates/portfolio/ # All public templates
│   └── static/              # CSS & JS
├── dashboard/               # Custom admin panel app
│   ├── views.py             # CRUD views, authentication, dashboard stats
│   ├── templates/dashboard/ # All admin templates
│   └── static/dashboard/    # Dashboard CSS & JS
├── templates/               # Global templates
├── media/                   # Uploaded files
└── manage.py
```

## Dashboard Login

| Field    | Value     |
|----------|-----------|
| Username | `admin`   |
| Password | `admin123`|

## Customization

1. **Change Profile Info**: Go to Dashboard → Profile
2. **Add Projects**: Dashboard → Projects → Add Project
3. **Manage Skills**: Dashboard → Skills
4. **Edit Experience**: Dashboard → Experience
5. **View Messages**: Dashboard → Messages

## Tech Stack

- **Backend**: Django 5+
- **Database**: SQLite
- **Frontend**: HTML5, CSS3 (Glassmorphism), Vanilla JavaScript
- **Charts**: Chart.js (CDN)
- **Fonts**: Inter, JetBrains Mono (Google Fonts)

## Screenshots

The portfolio features:
- Animated hero with floating gradient orbs
- Glassmorphism cards with backdrop blur
- Smooth scroll-reveal animations
- Animated skill progress bars
- Interactive experience timeline with tabs
- Working contact form that saves to database
- Dashboard with stat cards, line/doughnut charts, and recent activity
