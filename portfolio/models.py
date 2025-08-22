from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
  profile_pic = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
  profession = models.CharField(max_length=255, blank=True)
  about_me = models.TextField(blank=True)
  skills = models.TextField(blank=True,help_text="Comma separated list of skills (e.g. Web/App Dev, Game Dev e.t.c)" )
  technologies = models.TextField(blank=True, help_text="Comma separated list of Technologies proficient in (e.g. Django, Flutter/Dart, Flask, NodeJs, Native, React e.t.c)")

  github = models.URLField(blank=True, null=True)
  linkedin = models.URLField(blank=True, null=True)
  twitter = models.URLField(blank=True, null=True)
  personal_website = models.URLField(blank=True, null=True)
  resume = models.FileField(upload_to='resumes/', blank=True, null=True)

  def skill_list(self):
    return [skill.strip() for skill in self.skills.split(',') if skill.strip()]
  
  def tech_list(self):
    return [tech.strip() for tech in self.technologies.split(',') if tech.strip()]
  
  def __str__(self):
    return self.username

class Project(models.Model):
  title = models.CharField(max_length=100)
  description = models.TextField()
  thumbnail = models.ImageField(upload_to='thumbnail/', blank=True, null=True)
  github_url = models.URLField(blank=True, null=True)
  live_demo_url = models.URLField(blank=True, null=True)
  created_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.title
  
class Update(models.Model):
  project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='updates')
  title = models.CharField(max_length=100)
  content = models.TextField()
  created_at = models.DateField(auto_now_add=True)
  attachment = models.FileField(upload_to='attachments/', blank=True, null=True)

  def __str__(self):
    return f"Update for {self.project.title}: {self.title}"