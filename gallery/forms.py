from django import forms
from .models import artwork


class artworkform(forms.ModelForm):
    class Meta:
        model= artwork
        fields = ['title','image' , 'description']