from django import forms
from django.contrib.auth.forms import UserChangeForm
from .models import CustomUser, Project, Update

class UpdateProfileForm(UserChangeForm):
  class Meta:
    model = CustomUser
    fields = (
      'username', 'email', 'profile_pic', 'profession', 'about_me',
      'skills', 'technologies', 'github', 'linkedin', 'twitter', 'personal_website', 'resume',
    )

class ProjectForm(forms.ModelForm):
  class Meta:
    model = Project
    fields = ['title', 'description', 'thumbnail', 'github_url', 'live_demo_url']
    widgets = {
      'title': forms.TextInput(attrs={'class': 'form-control'}),
      'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
      'thumbnail': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
      'github_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://github.com/your-repo'}),
      'live_demo_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://your-live-demo.com'}),
    }
    labels = {
      'title': 'Project Title',
      'description': 'Project Description',
      'thumbnail': 'Project Thumbnail (optional)',
      'github_url': 'GitHub Repository URL',
      'live_demo_url': 'Live Demo URL',
    }

class ProjectUpdateForm(forms.ModelForm):
  class Meta:
    model = Update
    fields = ['title', 'content', 'attachment']
    widgets = {
      'title': forms.TextInput(attrs={'class': 'form-control'}),
      'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
      'attachment': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
    }
    labels = {
      'title': 'Update Title',
      'content': 'Update Description',
      'attachment': 'Optional File/Attachment',
    }
