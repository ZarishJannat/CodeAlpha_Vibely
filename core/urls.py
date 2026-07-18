from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Authentication
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Main views
    path('', views.home_view, name='home'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
    path('edit-profile/', views.edit_profile_view, name='edit_profile'),
    path('create-post/', views.create_post_view, name='create_post'),
    
    # Actions
    path('post/<int:post_id>/like/', views.like_post_view, name='like_post'),
    path('post/<int:post_id>/comment/', views.comment_post_view, name='comment_post'),
    path('user/<str:username>/follow/', views.follow_user_view, name='follow_user'),
    path('post/<int:post_id>/delete/', views.delete_post_view, name='delete_post'),
    path('post/<int:post_id>/edit/', views.edit_post_view, name='edit_post'),
    
    # Other
    path('notifications/', views.notifications_view, name='notifications'),
    path('search/', views.search_view, name='search'),
    path('user/<str:username>/followers/', views.followers_view, name='followers'),
    path('user/<str:username>/following/', views.following_view, name='following'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)