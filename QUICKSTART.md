# Django Portfolio - Quick Start Guide

## ✅ What's Been Set Up

Your Django Portfolio project is fully configured and ready to use! Here's what's included:

### Database & Models
- ✅ SQLite database with Django ORM models
- ✅ **Project Model**: Store your projects with images, links, and metadata
- ✅ **Skill Model**: Showcase skills by category with proficiency levels
- ✅ Database migrations applied and ready

### Admin Dashboard
- ✅ Django admin panel at `http://localhost:8000/admin/`
- ✅ Custom admin interface for Projects and Skills
- ✅ Superuser account created:
  - Username: `admin`
  - Password: `admin`

### Frontend Templates
- ✅ Responsive base template with modern gradient design
- ✅ Portfolio homepage with hero section, projects grid, and skills display
- ✅ Individual project detail pages
- ✅ Mobile-friendly with CSS Grid layout

### URL Routing
- ✅ `/` - Portfolio homepage
- ✅ `/project/<id>/` - Individual project details
- ✅ `/admin/` - Admin dashboard

### Configuration
- ✅ Media file uploads configured (for project images)
- ✅ Static files configured
- ✅ INSTALLED_APPS registered (projects, core)
- ✅ Template directory configured

---

## 🚀 Getting Started in 3 Steps

### Step 1: Navigate to Project
```bash
cd c:\django\my_portfolio
```

### Step 2: Start Development Server
```bash
python manage.py runserver
```
Server starts at: http://127.0.0.1:8000/

### Step 3: Add Content to Admin
1. Open http://127.0.0.1:8000/admin/
2. Login with `admin` / `admin`
3. Add projects and skills

---

## 📋 First Tasks

### Add Your First Project
1. Go to **Admin** → **Projects** → **Add Project**
2. Fill in:
   - Title: "My First Project"
   - Description: "A great project I built"
   - Technology: "Python, Django"
   - Upload an image
   - Add GitHub URL (optional)
3. Save and view on homepage

### Add Your Skills
1. Go to **Admin** → **Skills** → **Add Skill**
2. Add several skills like:
   - Python (Backend, 90%)
   - JavaScript (Frontend, 80%)
   - PostgreSQL (Database, 85%)
3. View them organized by category on the homepage

### Customize Your Profile
Edit `projects/views.py` line 10-11:
```python
'name': "Your Name",  # Change this
'bio': "Your bio here"  # And this
```

---

## 📁 Key Files Reference

| File | Purpose |
|------|---------|
| `manage.py` | Django management script |
| `my_portfolio/settings.py` | Project configuration |
| `my_portfolio/urls.py` | URL routing |
| `projects/models.py` | Project & Skill database models |
| `projects/views.py` | View logic |
| `projects/admin.py` | Admin interface setup |
| `projects/urls.py` | App-specific routes |
| `templates/base.html` | Base template with styling |
| `templates/portfolio/index.html` | Homepage |
| `templates/portfolio/project_detail.html` | Project detail page |

---

## 🎨 Customization Ideas

### Change Colors
Edit `templates/base.html` and replace color codes:
- `#667eea` (purple) → Your primary color
- `#764ba2` (darker purple) → Your secondary color

### Modify Layout
- Update grid columns in CSS
- Change spacing/padding values
- Adjust font sizes

### Add More Apps
Use the `core` app to add:
- Contact form
- Blog section
- Testimonials
- Experience timeline

---

## 🔧 Useful Commands

```bash
# Start server
python manage.py runserver

# Create migrations for model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Django interactive shell
python manage.py shell

# Create new superuser
python manage.py createsuperuser

# Collect static files (for production)
python manage.py collectstatic
```

---

## 📚 Development Tips

### Enable Django Shell
```bash
python manage.py shell
```
Then in shell:
```python
from projects.models import Project, Skill
projects = Project.objects.all()
for p in projects:
    print(p.title)
```

### Check for Issues
```bash
python manage.py check
```

### Create Database Backup
```bash
# SQLite just requires copying the file
copy db.sqlite3 db.sqlite3.backup
```

---

## 🚀 Next Steps for Production

1. **Use PostgreSQL**: Replace SQLite with PostgreSQL for reliability
2. **Generate New Secret Key**: Run in Django shell:
   ```python
   from django.core.management.utils import get_random_secret_key
   print(get_random_secret_key())
   ```
3. **Set DEBUG = False**: In settings.py
4. **Add ALLOWED_HOSTS**: List your domain
5. **Use HTTPS**: Enable SSL certificate
6. **Deploy**: Use Heroku, PythonAnywhere, AWS, or DigitalOcean

---

## 🐛 Troubleshooting

### Port 8000 Already in Use
```bash
python manage.py runserver 8001  # Use different port
```

### Images Not Showing
- Check `media/` directory exists
- Verify file was uploaded in admin
- Check file permissions

### Database Issues
```bash
# Reset database (WARNING: Deletes all data!)
rm db.sqlite3
python manage.py migrate
```

---

## 📞 Need Help?

- Check Django docs: https://docs.djangoproject.com/
- View inline comments in code files
- Refer to README.md for detailed documentation

---

**Happy building! 🎉**
Your portfolio is ready for action. Start adding your projects and showing your work!
