
from django.db import models
from .base_model import BaseModel
from django.urls import reverse
#from .comment_model import Comment


class Post(BaseModel):
    picture = models.ImageField(upload_to="post_pics", null=False, blank=True, verbose_name="Image")
    description = models.TextField(max_length=200, null=True, blank=True, verbose_name="Description")
    author = models.ForeignKey("accounts.InstagramUser", on_delete=models.CASCADE, blank=True, verbose_name="Author")
    like_count = models.IntegerField(default=0, verbose_name="Likes")
    comment_count = models.IntegerField(default=0, verbose_name="Comments")
    likes = models.ManyToManyField('accounts.InstagramUser', related_name='post_liked', blank=True, verbose_name="Likes")

    class Meta:
        db_table = 'posts'
        verbose_name = "post"
        verbose_name_plural = "posts"


#class Like_Post(models.Model):
#    post = models.ForeignKey('webapp.Post', related_name='post_liked', on_delete=models.SET_NULL, null=True, verbose_name="Post")
#    user = models.ForeignKey("accounts.InstagramUser", related_name='user_liked', on_delete=models.SET_NULL, null=True, verbose_name='User')
#
#
#    def __str__(self):
#        return self.post, self.user
#
#
#    class Meta:
#        db_table = 'likes'
#        verbose_name = "like"
#        verbose_name_plural = "likes"
