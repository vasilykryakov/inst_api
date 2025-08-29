from django.db import models

from django.db import models
from django.contrib.auth.models import AbstractUser
from django.urls import reverse


class InstagramUser(AbstractUser):
    picture = models.ImageField(upload_to="profile_pics", null=False, blank=True, default="None",
                                verbose_name="Picture")
    username = models.CharField(max_length=150, unique=True, null=False, blank=False, verbose_name="Username")
    user_info = models.TextField(max_length=200, null=True, blank=True, verbose_name="User Info")
    email = models.EmailField(max_length=150, unique=True, null=True, blank=True, verbose_name="Email")
    phone = models.CharField(max_length=11, unique=True, null=True, blank=True, verbose_name="Phone")
    sex = models.CharField(max_length=11, null=True, blank=True, verbose_name="Gender")
    posts = models.IntegerField(default=0, null=True, blank=True, verbose_name="Posts")
    subscribers = models.IntegerField(default=0, null=True, blank=True, verbose_name="Subscribers")
    subscriptions = models.IntegerField(default=0, null=True, blank=True, verbose_name="Subscriptions")


    def __str__(self):
        return self.username


    class Meta:
        db_table = "accounts"
        verbose_name = "User"
        verbose_name_plural = "Users"






class Subscribers(models.Model):
    subscriber_user = models.ForeignKey("accounts.InstagramUser", related_name='subscriber', on_delete=models.SET_NULL, null=True,verbose_name='subscriber')
    subscription_user = models.ForeignKey("accounts.InstagramUser", related_name='subscription', on_delete=models.SET_NULL, null=True, verbose_name='subscription')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created at')


    def __str__(self):
        return "{} --> {}".format(self.subscriber_user, self.subscription_user)

