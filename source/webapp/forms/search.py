from email.policy import default

from django import forms

class SimpleSearchForm(forms.Form):
    search = forms.CharField(max_length=100, required=False,  widget=forms.TextInput(attrs={'class': 'form-control'}) )
