# Vibely - Development Guide

## Project Overview
Vibely is a modern social media platform built with Django and vanilla JavaScript, inspired by Instagram, Threads, Facebook, and X (Twitter).

## Tech Stack
- **Backend**: Django 6.0.7
- **Frontend**: HTML, CSS, JavaScript (Vanilla)
- **Database**: SQLite (Django ORM)
- **Media**: Pillow for image processing

## Quick Start Commands

### Setup
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Seed database with dummy data
python manage.py seed_data

# Create superuser
python manage.py createsuperuser
```

### Development
```bash
# Run development server
python manage.py runserver

# Or use the start scripts
start.bat      # Windows
./start.sh     # Mac/Linux

# Collect static files
python manage.py collectstatic

# Check for issues
python manage.py check

# Open Django shell
python manage.py shell
```

### Database Management
```bash
# Create migrations after model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Reset database (WARNING: deletes all data)
del db.sqlite3
python manage.py migrate
python manage.py seed_data
```

## Project Structure

### Key Files
- `core/models.py` - Django models (User, Post, Comment, Like, Follow, Notification)
- `core/views.py` - View functions for all pages
- `core/urls.py` - App URL configuration
- `core/admin.py` - Admin panel configuration
- `vibely_project/settings.py` - Django settings
- `templates/` - HTML templates
- `static/css/style.css` - Main stylesheet
- `static/js/main.js` - JavaScript functionality

### Database Models
- **User**: Extended user model with profile picture, cover image, bio, stats
- **Post**: Text/image/video posts with captions
- **Comment**: Comments on posts
- **Like**: Post likes
- **Follow**: User relationships
- **Notification**: Follow/like/comment notifications

## Key Features Implemented

### Authentication
- Sign up with validation
- Login/logout
- Session management
- Online status tracking

### Social Features
- Home feed with followed users' posts
- User profiles with post grids
- Post creation (text/image/video)
- Like/unlike posts
- Comment system
- Follow/unfollow users
- Notifications (follow/like/comment)
- User search

### UI/UX
- Responsive design (mobile/tablet/desktop)
- Dark/light mode toggle
- Toast notifications
- Infinite scroll
- Form validation
- Image/video preview
- Character counters
- Loading states

## Custom Management Commands

### seed_data
Populates the database with realistic dummy data:
- 31 users (including admin)
- 30 posts (mixed content types)
- 162 comments
- 680 likes
- 366 follows
- 293 notifications

```bash
python manage.py seed_data
```

## Default Credentials

### Admin User
- Username: `admin`
- Password: `admin123`

### Test Users
- Any seeded user (alex_travels, sarah_fitness, etc.)
- Password: `password123`

## Important Configuration

### Settings (vibely_project/settings.py)
- Custom user model: `core.User`
- Media files stored in `media/`
- Static files in `static/`
- CORS enabled for development
- SQLite database

### URLs
- Home: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin/`
- Login: `http://127.0.0.1:8000/login/`
- Signup: `http://127.0.0.1:8000/signup/`

## Development Workflow

### Adding New Features
1. Update models in `core/models.py`
2. Create migrations: `python manage.py makemigrations`
3. Apply migrations: `python manage.py migrate`
4. Add views in `core/views.py`
5. Add URLs in `core/urls.py`
6. Create templates in `templates/`
7. Add styles in `static/css/style.css`
8. Add JavaScript in `static/js/main.js`

### Testing Changes
1. Run development server: `python manage.py runserver`
2. Access at `http://127.0.0.1:8000/`
3. Test functionality in browser
4. Check console for errors
6. Run `python manage.py check` for issues

## Common Issues & Solutions

### Static Files Not Loading
- Run `python manage.py collectstatic`
- Check STATIC_URL and STATICFILES_DIRS in settings
- Ensure `{% load static %}` in templates

### Media Files Not Uploading
- Check MEDIA_URL and MEDIA_ROOT in settings
- Ensure media directory exists and is writable
- Check file permissions

### Database Errors
- Delete `db.sqlite3` and re-run migrations
- Check model relationships
- Verify foreign key constraints

### Template Errors
- Check template inheritance
- Verify context variables in views
- Ensure template tags are properly closed

## CSS Variables
All colors and themes use CSS variables for easy customization:
- `--primary-color`: Main brand color
- `--background-color`: Page background
- `--card-background`: Card backgrounds
- `--text-primary`: Main text color
- `--text-secondary`: Secondary text color
- `--border-color`: Border colors

Dark mode uses `[data-theme="dark"]` attribute.

## JavaScript Features
- AJAX for likes/comments/follows
- Toast notifications
- Dark mode toggle
- Infinite scroll
- Form validation
- Image/video preview
- Character counters

## Deployment Checklist
- [ ] Set `DEBUG = False` in settings
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Set up production database (PostgreSQL)
- [ ] Configure static file serving
- [ ] Set up media storage (AWS S3)
- [ ] Use environment variables for secrets
- [ ] Enable HTTPS
- [ ] Configure CORS properly
- [ ] Set up logging
- [ ] Configure email backend

## Future Enhancement Ideas
- Real-time chat functionality
- Stories feature
- Direct messaging
- Post scheduling
- Analytics dashboard
- Advanced search with filters
- Hashtag pages
- Post bookmarking
- Video calling
- Groups/Communities
- Advanced privacy settings

## Notes
- Uses Django's built-in user authentication with custom User model
- All AJAX requests use CSRF tokens
- Responsive design works on all screen sizes
- Dark mode preference is saved in localStorage
- Images are served from external URLs in seeded data
- Uses FontAwesome for icons