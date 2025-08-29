from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from accounts.views import RegisterView, UserDetailView, subscribe_user, UserUpdateView  # , UserUpdateView


app_name = 'accounts'




urlpatterns = [
    path('accounts/register', RegisterView.as_view(), name='register'),
    path('accounts/login', LoginView.as_view(template_name="login.html"), name='login'),
    path('accounts/logout/', LogoutView.as_view(), name='logout'),
    path('profile/<int:pk>/', UserDetailView.as_view(), name='profile'),

    path('subscribe/user/<int:pk>/', subscribe_user, name='subscribe'),


    path('user/edit/<int:pk>/', UserUpdateView.as_view(), name='profile_edit'),
]