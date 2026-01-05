Classroom Feedback System

A modern Django-based web application that connects students with teachers to resolve academic doubts efficiently.

✨ Features

User Authentication: Complete registration/login system with student/teacher roles

Doubt Management: Students can create, view, and track their doubts

Teacher Responses: Teachers can reply to doubts and mark them as resolved

Rating System: Students rate teacher responses (0-5 stars)

Anonymous Feedback: Users can submit platform feedback anonymously

Responsive Design: Modern glass-morphism UI that works on all devices

Role-based Dashboard: Different views for students vs teachers

🏗️ Tech Stack

Backend: Django 4.2.16
Frontend: HTML5, CSS , Django Templates
Database: SQLite (default)
Styling: Custom CSS with gradients & animations
Forms: Django Forms with validation
Deployment-ready: Environment variables support

🚀 Quick Start

1. Clone & Setup

git clone <your-repo>
cd doubt-resolver
pip install -r requirements.txt

2. Environment Setup (create .env)

SECRET_KEY=your-django-secret-key
DEBUG=True

3. Database & Migrations

python manage.py makemigrations
python manage.py migrate

4. Create Superuser

python manage.py createsuperuser

5. Run Server

python manage.py runserver

Visit http://127.0.0.1:8000

👥 User Roles & Workflow
Students (is_student=True)

1. Register/Login → Dashboard
2. Create Doubt → Title + Description
3. View Doubts List → Pending/Resolved status
4. Rate teacher replies (after resolution)
5. Submit anonymous feedback

Teachers (is_teacher=True)

1. Register/Login → Dashboard  
2. View All Doubts → Reply/View option
3. Reply to doubts → Mark as resolved
4. View all platform feedback

📁 Project Structure

doubt_resolver/
├── manage.py
├── requirements.txt
├── doubtapp/
│   ├── models.py          # UserProfile, Doubt, Reply, Feedback
│   ├── views.py           # All CRUD operations
│   ├── forms.py           # Custom forms with validation
│   ├── urls.py            # URL routing
│   └── templates/
│       ├── main.html       # Base template
│       ├── auth/           # login, register, forgot password
│       ├── doubts/         # create, list, reply, rate
│       └── feedback/       # submit, list
└── static/css/main.css     # Glass morphism styling


🔑 Key Models

# UserProfile (One-to-One with User)
- is_student (Boolean)
- is_teacher (Boolean)

# Doubt
- title (CharField)
- description (TextField) 
- student (ForeignKey: UserProfile)
- is_resolved (Boolean)
- reply (OneToOne: Reply)

# Reply
- answer (TextField)
- doubt (OneToOneField: Doubt)
- rating (IntegerField 0-5)

# Feedback
- message (TextField)
- rating (IntegerField 1-5)
- created_at (DateTimeField)

🎨 UI Features

Glass Morphism: Frosted glass cards with backdrop blur

Gradient Buttons: Animated hover effects

Responsive: Mobile-first design

Interactive Lists: Hover animations on doubt cards

Form Validation: Real-time error display

🚀 Deployment

Heroku/Render

# Add Procfile
web: gunicorn doubtapp.wsgi

# Add runtime.txt
python-3.11.9

pip freeze > requirements.txt
git push heroku main

Environment Variables

SECRET_KEY=***
DEBUG=False
ALLOWED_HOSTS=yourdomain.com

📋 Future Enhancements

 Email notifications for replies

 Doubt categories/tags

 File/image upload with doubts

 Search & filtering

 Rich text editor

 Analytics dashboard

🐛 Troubleshooting

# Reset database
rm db.sqlite3
python manage.py makemigrations
python manage.py migrate

# Static files issue
python manage.py collectstatic

# Check URL patterns
python manage.py show_urls

