# Django Blog Application - Setup Guide

Complete step-by-step instructions to launch this blog application from zero.

## Prerequisites

Before starting, ensure you have:
- **Python 3.8 or higher** installed
- **pip** (Python package manager)
- A terminal/command prompt

### Check Python Installation

```bash
python3 --version
# Should display: Python 3.x.x
```

---

## Quick Start Summary

```bash
# 1. Navigate to project
cd /Users/viktorlevcenko/PycharmProjects/project58088

# 2. Install dependencies
pip3 install -r requirements.txt

# 3. Create database
python3 manage.py migrate

# 4. Create admin account
python3 manage.py createsuperuser

# 5. Start server
python3 manage.py runserver 8000

# 6. Open browser: http://127.0.0.1:8000/
```

---

## Step-by-Step Launch Instructions

### Step 1: Navigate to Project Directory

```bash
cd /Users/viktorlevcenko/PycharmProjects/project58088
```

### Step 2: Install Dependencies

Install all required Python packages from requirements.txt:

```bash
pip3 install -r requirements.txt
```

This will install:
- Django 5.x

To verify Django installation:
```bash
python3 -m django --version
# Should display: 5.2.8 or similar
```

**Alternative**: If you don't have the requirements.txt file, install Django directly:
```bash
pip3 install django
```

### Step 3: Apply Database Migrations

Create the SQLite database and all necessary tables:

```bash
python3 manage.py migrate
```

You should see output like:
```
Operations to perform:
  Apply all migrations: admin, auth, blog, contenttypes, sessions
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  ...
```

### Step 4: Create a Superuser (Admin Account)

Create an admin account to access the Django admin panel:

```bash
python3 manage.py createsuperuser
```

You'll be prompted to enter:
- **Username**: (e.g., `admin`)
- **Email**: (e.g., `admin@example.com`)
- **Password**: (enter twice to confirm)

**Note**: The password won't be visible as you type.

### Step 5: Start the Development Server

```bash
python3 manage.py runserver 8000
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

**Important**: Keep this terminal window open while using the application.

### Step 6: Access the Application

Open your web browser and navigate to:

- **Homepage**: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Admin Panel**: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## First Time Setup Checklist

- [ ] Navigate to project directory
- [ ] Install dependencies (`pip3 install -r requirements.txt`)
- [ ] Run migrations (`python3 manage.py migrate`)
- [ ] Create superuser (`python3 manage.py createsuperuser`)
- [ ] Start server (`python3 manage.py runserver 8000`)
- [ ] Access application at http://127.0.0.1:8000/

---

## Quick Start Guide

Once the server is running:

### For Regular Users

1. **Register an Account**
   - Click "Register" in the navigation
   - Fill in username, email, and password
   - Submit the form

2. **Login**
   - Click "Login"
   - Enter your credentials
   - You'll be redirected to the homepage

3. **Create a Blog Post**
   - Click "New Post" in the navigation
   - Enter a title and content
   - Click "Create Post"

4. **Rate and Comment**
   - Click on any post to view details
   - Click stars to rate (1-5)
   - Scroll down to add a comment

### For Admins

1. **Access Admin Panel**
   - Go to http://127.0.0.1:8000/admin/
   - Login with your superuser credentials

2. **Manage Content**
   - View all posts, comments, and ratings
   - Edit or delete any content
   - Manage user accounts

---

## Stopping the Server

To stop the development server:
- Press `CTRL+C` in the terminal where the server is running

---

## Troubleshooting

### Issue: "Port already in use"

If you see an error that port 8000 is already in use:

```bash
# Use a different port
python3 manage.py runserver 8080
```

Then access at: http://127.0.0.1:8080/

### Issue: "No module named django"

Django is not installed. Install it:

```bash
pip3 install django
```

### Issue: Database tables don't exist

You forgot to run migrations:

```bash
python3 manage.py migrate
```

### Issue: Static files not loading

Collect static files:

```bash
python3 manage.py collectstatic
```

---

## Project Structure

```
project58088/
├── blog_core/          # Main project settings
├── blog/               # Blog app (posts, comments, ratings)
├── users/              # User authentication app
├── templates/          # HTML templates
├── static/             # CSS, JavaScript, images
├── db.sqlite3          # SQLite database
├── requirements.txt    # Python dependencies
└── manage.py           # Django management script
```

---

## Default Test Accounts

If you've been following the tutorial, these test accounts exist:

**Admin Account**:
- Username: `admin`
- Password: `admin123`

**Test User**:
- Username: `testuser2`
- Password: `SecurePass123!`

---

## Features

- ✅ User registration and authentication
- ✅ Create, read, update, delete blog posts
- ✅ 5-star rating system
- ✅ Comment on posts
- ✅ Responsive Bootstrap 5 design
- ✅ Django admin panel
- ✅ SQLite database

---

## Support

For issues or questions, refer to:
- Django documentation: https://docs.djangoproject.com/
- Bootstrap documentation: https://getbootstrap.com/docs/

---

## Production Deployment (Future)

**Warning**: This setup is for development only. Never use `runserver` in production.

For production deployment, you'll need:
- A production-ready web server (Gunicorn, uWSGI)
- A proper database (PostgreSQL, MySQL)
- Static file serving configuration
- Environment variables for secrets
- HTTPS configuration

Consult Django's deployment documentation before deploying to production.
