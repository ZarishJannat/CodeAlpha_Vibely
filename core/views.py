from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.urls import reverse
from .models import User, Post, Comment, Like, Follow, Notification
from django.utils import timezone
from datetime import timedelta


def wants_json_response(request):
    """Return JSON for AJAX form posts, while preserving normal Django redirects."""
    accept = request.headers.get('Accept', '')
    return request.headers.get('X-Requested-With') == 'XMLHttpRequest' or 'application/json' in accept


def form_error_response(request, template_name, message, status=400):
    messages.error(request, message)
    if wants_json_response(request):
        return JsonResponse({'success': False, 'message': message}, status=status)
    return render(request, template_name)


def form_success_response(request, redirect_url, message):
    messages.success(request, message)
    if wants_json_response(request):
        return JsonResponse({'success': True, 'redirect_url': redirect_url, 'message': message})
    return redirect(redirect_url)

def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return render(request, 'auth/signup.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return render(request, 'auth/signup.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return render(request, 'auth/signup.html')
        
        if len(password) < 8:
            messages.error(request, 'Password must be at least 8 characters')
            return render(request, 'auth/signup.html')
        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        login(request, user)
        return redirect('home')
    
    return render(request, 'auth/signup.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            user.online_status = True
            user.save()
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'auth/login.html')

@login_required
def logout_view(request):
    request.user.online_status = False
    request.user.save()
    logout(request)
    return redirect('login')

@login_required
def home_view(request):
    # Get posts from users that current user follows + their own posts
    following_ids = [f.following.id for f in Follow.objects.filter(follower=request.user)]
    following_ids.append(request.user.id)
    
    posts = Post.objects.filter(user_id__in=following_ids).select_related('user').prefetch_related('likes', 'comments')
    
    # If no posts or no follows, show all posts
    if not posts.exists():
        posts = Post.objects.all().select_related('user').prefetch_related('likes', 'comments')
    
    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Check if current user liked each post
    for post in page_obj:
        post.is_liked = Like.objects.filter(post=post, user=request.user).exists()
        post.is_following = Follow.objects.filter(follower=request.user, following=post.user).exists()
    
    # Get suggested users
    suggested_users = User.objects.exclude(id__in=following_ids).exclude(id=request.user.id)[:5]
    
    # Get unread notification count
    unread_count = Notification.objects.filter(recipient=request.user, is_read=False).count()
    
    context = {
        'page_obj': page_obj,
        'suggested_users': suggested_users,
        'unread_count': unread_count,
    }
    return render(request, 'home.html', context)

@login_required
def profile_view(request, username):
    user = get_object_or_404(User, username=username)
    posts = Post.objects.filter(user=user).order_by('-created_at')
    
    is_following = False
    if request.user.is_authenticated:
        is_following = Follow.objects.filter(follower=request.user, following=user).exists()
    
    # Check if current user liked each post
    for post in posts:
        post.is_liked = Like.objects.filter(post=post, user=request.user).exists()
    
    context = {
        'profile_user': user,
        'posts': posts,
        'is_following': is_following,
    }
    return render(request, 'profile.html', context)

@login_required
def edit_profile_view(request):
    if request.method == 'POST':
        user = request.user
        user.bio = request.POST.get('bio', '')
        
        if request.FILES.get('profile_picture'):
            user.profile_picture = request.FILES.get('profile_picture')
        
        if request.FILES.get('cover_image'):
            user.cover_image = request.FILES.get('cover_image')

        try:
            user.save()
        except Exception:
            return form_error_response(
                request,
                'edit_profile.html',
                'Profile could not be saved. Please check your upload and try again.',
                status=400,
            )

        return form_success_response(
            request,
            reverse('profile', kwargs={'username': user.username}),
            'Profile updated successfully',
        )
    
    return render(request, 'edit_profile.html')

@login_required
def create_post_view(request):
    if request.method == 'POST':
        content_type = request.POST.get('content_type', 'text')
        content = request.POST.get('content', '').strip()
        caption = request.POST.get('caption', '').strip()
        image = request.FILES.get('image')
        video = request.FILES.get('video')

        if content_type == 'text' and not content:
            return form_error_response(request, 'create_post.html', 'Please write something before posting.')

        if content_type == 'image' and not image:
            return form_error_response(request, 'create_post.html', 'Please choose an image before posting.')

        if content_type == 'video' and not video:
            return form_error_response(request, 'create_post.html', 'Please choose a video before posting.')

        try:
            post = Post.objects.create(
                user=request.user,
                content_type=content_type,
                content=content if content_type == 'text' else '',
                caption=caption,
                image=image if content_type == 'image' else None,
                video=video if content_type == 'video' else None,
            )
        except Exception:
            return form_error_response(
                request,
                'create_post.html',
                'Post could not be created. Please check your upload and try again.',
                status=400,
            )

        request.user.posts_count = Post.objects.filter(user=request.user).count()
        request.user.save(update_fields=['posts_count'])

        return form_success_response(request, reverse('home'), 'Post created successfully')

    return render(request, 'create_post.html')

@login_required
def like_post_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    like, created = Like.objects.get_or_create(
        post=post,
        user=request.user
    )
    
    if created:
        post.likes_count += 1
        post.save()
        
        # Create notification
        if post.user != request.user:
            Notification.objects.create(
                recipient=post.user,
                sender=request.user,
                notification_type='like',
                post=post
            )
        
        return JsonResponse({'liked': True, 'likes_count': post.likes_count})
    else:
        like.delete()
        post.likes_count -= 1
        post.save()
        return JsonResponse({'liked': False, 'likes_count': post.likes_count})

@login_required
def comment_post_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method != 'POST':
        return JsonResponse({'success': False, 'message': 'POST required'}, status=405)

    content = request.POST.get('content', '').strip()
    if not content:
        return JsonResponse({'success': False, 'message': 'Please enter a comment'}, status=400)

    comment = Comment.objects.create(
        post=post,
        user=request.user,
        content=content
    )
    post.comments_count = Comment.objects.filter(post=post).count()
    post.save(update_fields=['comments_count'])

    if post.user != request.user:
        Notification.objects.create(
            recipient=post.user,
            sender=request.user,
            notification_type='comment',
            post=post,
            comment=comment
        )

    return JsonResponse({
        'success': True,
        'comment': {
            'user': comment.user.username,
            'content': comment.content,
            'created_at': comment.created_at.strftime('%Y-%m-%d %H:%M')
        },
        'comments_count': post.comments_count
    })

@login_required
def follow_user_view(request, username):
    user_to_follow = get_object_or_404(User, username=username)
    
    if user_to_follow == request.user:
        return JsonResponse({'success': False, 'message': 'Cannot follow yourself'})
    
    follow, created = Follow.objects.get_or_create(
        follower=request.user,
        following=user_to_follow
    )
    
    if created:
        request.user.following_count += 1
        user_to_follow.followers_count += 1
        request.user.save()
        user_to_follow.save()
        
        # Create notification
        Notification.objects.create(
            recipient=user_to_follow,
            sender=request.user,
            notification_type='follow'
        )
        
        return JsonResponse({
            'following': True,
            'followers_count': user_to_follow.followers_count,
            'following_count': request.user.following_count
        })
    else:
        follow.delete()
        request.user.following_count -= 1
        user_to_follow.followers_count -= 1
        request.user.save()
        user_to_follow.save()
        
        return JsonResponse({
            'following': False,
            'followers_count': user_to_follow.followers_count,
            'following_count': request.user.following_count
        })

@login_required
def notifications_view(request):
    notifications = Notification.objects.filter(recipient=request.user).order_by('-created_at')
    
    # Mark as read
    notifications.update(is_read=True)
    
    unread_count = Notification.objects.filter(recipient=request.user, is_read=False).count()
    
    context = {
        'notifications': notifications,
        'unread_count': unread_count,
    }
    return render(request, 'notifications.html', context)

@login_required
def search_view(request):
    query = request.GET.get('q', '')
    users = []
    
    if query:
        users = User.objects.filter(username__icontains=query).exclude(id=request.user.id)
    
    context = {
        'users': users,
        'query': query,
    }
    return render(request, 'search.html', context)

@login_required
def delete_post_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if post.user == request.user:
        post.user.posts_count -= 1
        post.user.save()
        post.delete()
        messages.success(request, 'Post deleted successfully')
    
    return redirect('profile', username=request.user.username)

@login_required
def followers_view(request, username):
    user = get_object_or_404(User, username=username)
    followers = Follow.objects.filter(following=user).select_related('follower')
    users_list = [follow.follower for follow in followers]
    
    # Check if current user is following each user
    for user_item in users_list:
        user_item.is_following = Follow.objects.filter(follower=request.user, following=user_item).exists()
    
    context = {
        'profile_user': user,
        'users': users_list,
        'title': 'Followers',
    }
    return render(request, 'followers_list.html', context)

@login_required
def following_view(request, username):
    user = get_object_or_404(User, username=username)
    following = Follow.objects.filter(follower=user).select_related('following')
    users_list = [follow.following for follow in following]
    
    # Check if current user is following each user
    for user_item in users_list:
        user_item.is_following = Follow.objects.filter(follower=request.user, following=user_item).exists()
    
    context = {
        'profile_user': user,
        'users': users_list,
        'title': 'Following',
    }
    return render(request, 'followers_list.html', context)

@login_required
def edit_post_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if post.user != request.user:
        messages.error(request, 'You can only edit your own posts')
        return redirect('home')
    
    if request.method == 'POST':
        post.caption = request.POST.get('caption', post.caption)
        
        if request.FILES.get('image'):
            post.image = request.FILES.get('image')
            post.content_type = 'image'
        
        if request.FILES.get('video'):
            post.video = request.FILES.get('video')
            post.content_type = 'video'
        
        post.save()
        messages.success(request, 'Post updated successfully')
        return redirect('home')
    
    return render(request, 'edit_post.html', {'post': post})
