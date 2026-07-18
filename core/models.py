from django.db import models
from django.contrib.auth.models import AbstractUser
from django.templatetags.static import static
from django.utils import timezone
import os
import uuid

def get_profile_image_path(instance, filename):
    return os.path.join('profile_images', str(instance.id), filename)

def get_post_image_path(instance, filename):
    # instance.id is still None here for a brand-new post (the file is
    # saved to storage before the row gets its auto-increment id), so we
    # group by user id instead and make the filename unique to avoid
    # collisions between different posts.
    ext = filename.rsplit('.', 1)[-1] if '.' in filename else ''
    unique_name = f'{uuid.uuid4().hex}.{ext}' if ext else uuid.uuid4().hex
    return os.path.join('post_images', str(instance.user_id), unique_name)

class User(AbstractUser):
    profile_picture = models.ImageField(upload_to=get_profile_image_path, blank=True, null=True, default='default_profile.png')
    cover_image = models.ImageField(upload_to='cover_images/', blank=True, null=True)
    bio = models.TextField(max_length=500, blank=True)
    followers_count = models.IntegerField(default=0)
    following_count = models.IntegerField(default=0)
    posts_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    online_status = models.BooleanField(default=False)

    @property
    def profile_picture_url(self):
        """Always returns a usable <img src>, even for users still on the
        placeholder default (which is a bare filename, not a real uploaded
        file, so .url on it would 404)."""
        if self.profile_picture and self.profile_picture.name != 'default_profile.png':
            try:
                return self.profile_picture.url
            except ValueError:
                pass
        return static('images/default-avatar.svg')

    def __str__(self):
        return self.username

class Post(models.Model):
    CONTENT_TYPES = (
        ('text', 'Text'),
        ('image', 'Image'),
        ('video', 'Video'),
    )
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    content_type = models.CharField(max_length=10, choices=CONTENT_TYPES, default='text')
    content = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to=get_post_image_path, blank=True, null=True)
    video = models.FileField(upload_to='post_videos/', blank=True, null=True)
    caption = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    likes_count = models.IntegerField(default=0)
    comments_count = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.user.username} - {self.content_type} post'

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.user.username} - {self.content[:20]}'

class Like(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('post', 'user')
    
    def __str__(self):
        return f'{self.user.username} likes {self.post.id}'

class Follow(models.Model):
    follower = models.ForeignKey(User, on_delete=models.CASCADE, related_name='following')
    following = models.ForeignKey(User, on_delete=models.CASCADE, related_name='followers')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('follower', 'following')
    
    def __str__(self):
        return f'{self.follower.username} follows {self.following.username}'

class Notification(models.Model):
    NOTIFICATION_TYPES = (
        ('follow', 'Follow'),
        ('like', 'Like'),
        ('comment', 'Comment'),
    )
    
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_notifications')
    notification_type = models.CharField(max_length=10, choices=NOTIFICATION_TYPES)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, null=True, blank=True, related_name='notifications')
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.sender.username} {self.notification_type} {self.recipient.username}'
