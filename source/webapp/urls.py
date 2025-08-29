from django.urls import path
from webapp.views import PostsView, PostCreateView, PostView, PostUpdateView, PostDeleteView, CommentCreateView, \
    LikeView

app_name = 'webapp'

urlpatterns = [

    path('', PostsView.as_view(), name="main"),
    path('post/add/', PostCreateView.as_view(), name="create_post"),
    path('post/<int:pk>/', PostView.as_view(), name="post_detail"),
    path('post/<int:pk>/update/', PostUpdateView.as_view(), name="update_post"),
    path('post/<int:pk>/delete/', PostDeleteView.as_view(), name="delete_post"),

    path('like/post/<int:pk>/', LikeView.as_view(),  name="like_post"),


    path("comment/add/<int:pk>", CommentCreateView.as_view(), name="add_comment"),

]