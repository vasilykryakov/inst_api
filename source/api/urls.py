from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from api.views import LogoutView, LikeView
from api.views import PostView

app_name = 'api'


urlpatterns = [
    path('posts/', PostView.as_view(), name='posts'),
    path('posts/<int:pk>/', PostView.as_view(), name='posts'),

    path('posts/like/<int:pk>/', LikeView.as_view(), name='posts'),


    path('login/', obtain_auth_token, name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),


]