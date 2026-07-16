from django import forms

from .models import PostBlog

class NewPostForm(forms.ModelForm):
    class Meta:
        model = PostBlog
        fields  = ['title' , 'description' , 'status']