from django import forms
from accounts.models import InstagramUser
from django.contrib.auth.forms import UserCreationForm

class RegistrationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = InstagramUser
        fields = ('username', 'user_info', 'email', 'phone', 'password1', 'password2', 'first_name', 'last_name', 'sex', 'picture', )