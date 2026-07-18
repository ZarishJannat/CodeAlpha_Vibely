# Vibely - Modern Social Media Platform

A full-featured social media platform inspired by Instagram, Threads, Facebook, and X (Twitter). Built with Django and vanilla JavaScript, featuring a clean, responsive UI and real-time interactions.

## Features

### Core Features
- **Authentication System**: User sign up, login, logout with password validation
- **Home Feed**: Dynamic feed showing posts from followed users with pagination
- **User Profiles**: Profile pictures, cover images, bio, stats (followers, following, posts)
- **Post Creation**: Support for text, image, and video posts with captions
- **Social Interactions**: Like/unlike posts, comment system, follow/unfollow users
- **Notifications**: Real-time notifications for follows, likes, and comments
- **Search**: Search users by username
- **Responsive Design**: Mobile-friendly interface that works on all devices

### Extra Features
- **Dark/Light Mode**: Toggle between themes with persistence
- **Toast Notifications**: Real-time feedback for user actions
- **Infinite Scroll**: Load more posts as you scroll
- **Form Validation**: Client-side validation with visual feedback
- **Image/Video Preview**: Preview media before uploading
- **Character Counters**: Track caption length
- **Skeleton Loading**: Smooth loading states
- **Empty States**: Beautiful empty state designs

## Tech Stack

- **Backend**: Django 6.0.7
- **Frontend**: HTML, CSS, JavaScript (Vanilla)
- **Database**: SQLite (Django ORM)
- **Media Handling**: Pillow for image processing

## Project Structure

```
Vibely/
├── core/
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py    # Database seeding script
│   ├── migrations/              # Database migrations
│   ├── admin.py                # Admin configuration
│   ├── models.py               # Django models
│   ├── urls.py                 # App URLs
│   └── views.py                # View functions
├── media/                      # User uploaded content
├── static/
│   ├── css/
│   │   └── style.css          # Main stylesheet
│   └── js/
│       └── main.js            # JavaScript functionality
├── templates/
│   ├── auth/
│   │   ├── login.html
│   │   └── signup.html
│   ├── base.html              # Base template
│   ├── create_post.html
│   ├── edit_profile.html
│   ├── home.html
│   ├── notifications.html
│   ├── profile.html
│   └── search.html
├── vibely_project/
│   ├── settings.py            # Django settings
│   ├── urls.py                # Project URLs
│   └── wsgi.py
├── manage.py
├── requirements.txt
└── README.md
```

## Installation

1. **Clone the repository**
   ```bash
   cd Vibely
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Mac/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Seed the database with dummy data**
   ```bash
   python manage.py seed_data
   ```

7. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

8. **Run the development server**
   ```bash
   python manage.py runserver
   ```

9. **Access the application**
   - Open your browser and navigate to `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## Default Credentials

After seeding the database, you can use:
- **Admin**: Username: `admin`, Password: `admin123`
- **Test Users**: Any of the seeded users with password: `password123`

## Database Models

### User
- Extends Django's AbstractUser
- Profile picture, cover image, bio
- Follower/following/post counts
- Online status

### Post
- Content types: text, image, video
- Caption with hashtag support
- Like and comment counts
- Timestamps

### Comment
- Linked to posts and users
- Content and timestamp

### Like
- Links users to posts they like
- Prevents duplicate likes

### Follow
- Links followers to following users
- Timestamps

### Notification
- Types: follow, like, comment
- Read/unread status
- Links to related posts/comments

## API Endpoints

### Authentication
- `POST /signup/` - User registration
- `POST /login/` - User login
- `POST /logout/` - User logout

### Main Views
- `GET /` - Home feed
- `GET /profile/<username>/` - User profile
- `GET /edit-profile/` - Edit profile
- `GET /create-post/` - Create post
- `POST /create-post/` - Submit post

### Actions
- `POST /post/<id>/like/` - Like/unlike post
- `POST /post/<id>/comment/` - Add comment
- `POST /user/<username>/follow/` - Follow/unfollow user
- `POST /post/<id>/delete/` - Delete post

### Other
- `GET /notifications/` - View notifications
- `GET /search/` - Search users

## Features Implementation

### Authentication
- Custom user model with additional fields
- Password validation with Django's built-in validators
- Session management with online status tracking

### Feed System
- Shows posts from followed users
- Falls back to all posts if no follows
- Pagination support (10 posts per page)
- Real-time like/follow status

### Profile System
- Grid view for user posts
- Edit profile with image upload
- Follow/unfollow functionality
- Stats display (followers, following, posts)

### Post System
- Three content types: text, image, video
- Media upload with preview
- Caption with hashtag support
- Delete own posts

### Notification System
- Real-time notifications
- Read/unread status
- Notification types: follow, like, comment
- Unread count display

### Search
- Username search
- Instant results
- User cards with stats

## UI/UX Features

### Responsive Design
- Mobile-first approach
- Breakpoints for tablet and desktop
- Adaptive navigation

### Dark Mode
- Toggle between themes
- Local storage persistence
- Smooth transitions

### Toast Notifications
- Success/error messages
- Auto-dismiss after 3 seconds
- Beautiful animations

### Form Validation
- Client-side validation
- Visual error indicators
- Real-time feedback

### Loading States
- Button loading states
- Skeleton loaders
- Smooth transitions

## Development

### Adding New Features

1. **Add models**: Edit `core/models.py`
2. **Create migrations**: `python manage.py makemigrations`
3. **Apply migrations**: `python manage.py migrate`
4. **Add views**: Edit `core/views.py`
5. **Add URLs**: Edit `core/urls.py`
6. **Create templates**: Add to `templates/`
7. **Add styles**: Edit `static/css/style.css`
8. **Add JavaScript**: Edit `static/js/main.js`

### Seeding Data

Run the seed command to populate the database with realistic dummy data:
```bash
python manage.py seed_data
```

This creates:
- 31 users (including admin)
- 30 posts (mixed text, image, video)
- 162 comments
- 680 likes
- 366 follows
- 293 notifications

## Deployment

For production deployment:

1. **Set DEBUG to False** in settings.py
2. **Configure ALLOWED_HOSTS**
3. **Use a production database** (PostgreSQL recommended)
4. **Set up static files serving**
5. **Configure media file storage** (AWS S3 recommended)
6. **Use environment variables** for sensitive data
7. **Set up HTTPS** with a valid SSL certificate

## Contributing

This is a portfolio/internship project. Contributions are welcome but please follow the existing code style and patterns.

## License

This project is for educational purposes.

## Future Enhancements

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

## Contact

For questions or feedback, please open an issue in the repository.

---

Built with ❤️ using Django and vanilla JavaScript