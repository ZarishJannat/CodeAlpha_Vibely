from django.core.management.base import BaseCommand
from django.utils import timezone
from core.models import User, Post, Comment, Like, Follow, Notification
import random
from datetime import timedelta
import os

class Command(BaseCommand):
    help = 'Seed the database with realistic dummy data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database with dummy data...')
        
        # Clear existing data
        User.objects.exclude(username='admin').delete()
        Post.objects.all().delete()
        Comment.objects.all().delete()
        Like.objects.all().delete()
        Follow.objects.all().delete()
        Notification.objects.all().delete()
        
        # Sample data
        usernames = [
            'alex_travels', 'sarah_fitness', 'mike_tech', 'emma_food', 'john_music',
            'lisa_art', 'david_gaming', 'anna_style', 'chris_sports', 'sophie_books',
            'ryan_photos', 'zoe_dance', 'kevin_coding', 'nina_yoga', 'tom_movies',
            'julia_design', 'mark_crypto', 'lucy_travel', 'jack_fitness', 'mia_cooking',
            'luke_gaming', 'grace_music', 'sam_art', 'rachel_food', 'dan_tech',
            'chloe_style', 'ben_sports', 'emma_books', 'alex_photo', 'oliver_dance'
        ]
        
        bios = [
            'Living my best life ✨',
            'Fitness enthusiast 💪',
            'Tech lover & coder 🖥️',
            'Foodie 🍕 | Traveler ✈️',
            'Music is life 🎵',
            'Artist & creator 🎨',
            'Gamer by day, coder by night 🎮',
            'Fashion & lifestyle 👗',
            'Sports addict ⚽',
            'Bookworm 📚',
            'Photography 📸 | Nature lover 🌿',
            'Dance like nobody\'s watching 💃',
            'Building the future one line at a time 💻',
            'Yoga & meditation 🧘‍♀️',
            'Movie buff 🎬',
            'UI/UX Designer 🎨',
            'Crypto investor 📈',
            'Travel blogger ✈️',
            'Fitness coach 💪',
            'Home chef 🍳',
            'Professional gamer 🎮',
            'Singer & songwriter 🎤',
            'Digital artist 🎨',
            'Personal trainer 🏋️',
            'Reviewing the latest tech 📱',
            'Fashion blogger 👗',
            'Sports analyst ⚽',
            'Book reviewer 📚',
            'Portrait photographer 📸',
            'Dance instructor 💃'
        ]
        
        captions = [
            'Beautiful day for an adventure! #explore #nature',
            'Morning workout done ✅ #fitness #motivation',
            'Just shipped a new feature! 🚀 #coding #tech',
            'This burger is amazing 🍔 #foodie #delicious',
            'New music Friday! 🎵 #music #newrelease',
            'Finished this painting today 🎨 #art #creative',
            'Gaming night with friends 🎮 #gaming #fun',
            'OOTD for today 👗 #fashion #style',
            'Game day! ⚽ #sports #football',
            'Currently reading this masterpiece 📚 #books #reading',
            'Sunset views 🌅 #photography #nature',
            'Dance practice paying off 💃 #dance #progress',
            'Debugging all night 💻 #coding #programming',
            'Morning yoga flow 🧘‍♀️ #yoga #wellness',
            'Movie marathon weekend 🎬 #movies #weekend',
            'New design project launched 🎨 #design #ui',
            'Bitcoin to the moon 🚀 #crypto #investing',
            'Travel diaries: Paris edition ✈️ #travel #paris',
            'Leg day complete 💪 #fitness #gym',
            'Homemade pasta from scratch 🍝 #cooking #food',
            'Victory royale! 🏆 #gaming #fortnite',
            'Studio session 🎤 #music #recording',
            'Digital art progress 🎨 #art #digital',
            'Training starts at 5am ⏰ #fitness #discipline',
            'Unboxing the latest iPhone 📱 #tech #apple',
            'Summer vibes only ☀️ #fashion #summer',
            'Championship game tonight 🏀 #sports #basketball',
            'Book recommendation of the month 📚 #books #mustread',
            'Portrait session results 📸 #photography #portrait',
            'Choreography complete 💃 #dance #newchoreography'
        ]
        
        comments = [
            'This is amazing! 🔥',
            'Love this! ❤️',
            'Incredible shot! 📸',
            'Goals! 🙌',
            'This made my day 😊',
            'So inspiring! ✨',
            'Keep it up! 💪',
            'Wow! Just wow! 🤩',
            'This is everything! 💕',
            'Absolutely stunning! 🌟',
            'Can\'t stop watching this! 😍',
            'You\'re crushing it! 🎯',
            'This is art! 🎨',
            'Speechless! 🤐',
            'Best content ever! 🏆',
            'How do you do this?! 🤯',
            'This deserves more attention! 👏',
            'Pure talent! ⭐',
            'This is what I needed today! 💫',
            'Sending love! ❤️',
            'This is next level! 🚀',
            'You never disappoint! 🌈',
            'This is gold! 🥇',
            'Absolutely beautiful! 🌸',
            'Can\'t wait for more! 🎉'
        ]
        
        # Create users
        users = []
        for i, (username, bio) in enumerate(zip(usernames, bios)):
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'email': f'{username}@example.com',
                    'bio': bio,
                    'profile_picture': f'https://i.pravatar.cc/150?img={i+1}',
                    'followers_count': random.randint(10, 500),
                    'following_count': random.randint(20, 300),
                    'posts_count': random.randint(5, 50),
                    'online_status': random.choice([True, False])
                }
            )
            if created:
                user.set_password('password123')
                user.save()
            users.append(user)
            self.stdout.write(f'{"Created" if created else "Updated"} user: {username}')
        
        # Create admin user
        admin, created = User.objects.update_or_create(
            username='admin',
            defaults={
                'email': 'admin@vibely.com',
                'bio': 'Platform Administrator',
                'profile_picture': 'https://i.pravatar.cc/150?img=68',
                'is_superuser': True,
                'is_staff': True
            }
        )
        if created:
            admin.set_password('admin123')
            admin.save()
        users.append(admin)
        
        # Create posts
        posts = []
        for i in range(30):
            user = random.choice(users)
            # For now, create mostly text posts with external image URLs in content
            content_type = random.choice(['text', 'text', 'text', 'image'])  # More text posts
            post = Post.objects.create(
                user=user,
                content_type=content_type,
                content=random.choice(captions) if content_type == 'text' else '',
                caption=random.choice(captions),
                created_at=timezone.now() - timedelta(days=random.randint(0, 30))
            )
            
            # For image posts, store the URL in content instead of image field
            if content_type == 'image':
                post.content = f'https://picsum.photos/600/600?random={i}'
                post.content_type = 'text'  # Treat as text with image URL
            
            post.save()
            posts.append(post)
            self.stdout.write(f'Created post: {content_type} post by {user.username}')
        
        # Create comments
        for post in posts:
            num_comments = random.randint(0, 10)
            for _ in range(num_comments):
                commenter = random.choice(users)
                if commenter != post.user:
                    comment = Comment.objects.create(
                        post=post,
                        user=commenter,
                        content=random.choice(comments),
                        created_at=post.created_at + timedelta(minutes=random.randint(1, 60))
                    )
                    post.comments_count += 1
            post.save()
        
        # Create likes
        for post in posts:
            num_likes = random.randint(5, 50)
            likers = random.sample(users, min(num_likes, len(users)))
            for liker in likers:
                if liker != post.user:
                    Like.objects.create(
                        post=post,
                        user=liker,
                        created_at=post.created_at + timedelta(minutes=random.randint(1, 1440))
                    )
                    post.likes_count += 1
            post.save()
        
        # Create follows
        for user in users:
            num_following = random.randint(5, 20)
            following = random.sample([u for u in users if u != user], min(num_following, len(users)-1))
            for follow_user in following:
                Follow.objects.create(
                    follower=user,
                    following=follow_user,
                    created_at=timezone.now() - timedelta(days=random.randint(1, 365))
                )
                user.following_count += 1
                follow_user.followers_count += 1
            user.save()
        
        # Create notifications
        for user in users:
            # Follow notifications
            followers = Follow.objects.filter(following=user)
            for follow in followers[:5]:
                Notification.objects.create(
                    recipient=user,
                    sender=follow.follower,
                    notification_type='follow',
                    created_at=follow.created_at
                )
            
            # Like notifications
            user_posts = Post.objects.filter(user=user)
            for post in user_posts[:3]:
                likes = Like.objects.filter(post=post)
                for like in likes[:3]:
                    Notification.objects.create(
                        recipient=user,
                        sender=like.user,
                        notification_type='like',
                        post=post,
                        created_at=like.created_at
                    )
            
            # Comment notifications
            for post in user_posts[:3]:
                comments = Comment.objects.filter(post=post)
                for comment in comments[:2]:
                    Notification.objects.create(
                        recipient=user,
                        sender=comment.user,
                        notification_type='comment',
                        post=post,
                        comment=comment,
                        created_at=comment.created_at
                    )
        
        # Update user posts count
        for user in users:
            user.posts_count = Post.objects.filter(user=user).count()
            user.save()
        
        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
        self.stdout.write(f'Created {len(users)} users')
        self.stdout.write(f'Created {len(posts)} posts')
        self.stdout.write(f'Created {Comment.objects.count()} comments')
        self.stdout.write(f'Created {Like.objects.count()} likes')
        self.stdout.write(f'Created {Follow.objects.count()} follows')
        self.stdout.write(f'Created {Notification.objects.count()} notifications')