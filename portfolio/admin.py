from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .forms import UpdateProfileForm
from .models import CustomUser, Project, Update

class CustomUserAdmin(UserAdmin):
  form = UpdateProfileForm
  model = CustomUser
  list_display = ['username', 'email', 'profession', 'is_staff']
  fieldsets = UserAdmin.fieldsets + (
    (None, {'fields': (
      'profile_pic', 'profession', 'about_me',
      'skills', 'technologies', 'github', 'linkedin', 'twitter', 'personal_website', 'resume'
    )}),
  )

admin.site.register(CustomUser, CustomUserAdmin)

class ProjectUpdateInline(admin.TabularInline):
  model = Update
  extra = 1

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
  list_display = ('title', 'created_by', 'created_at', 'github_url', 'live_demo_url')
  inlines = [ProjectUpdateInline]
  search_fields = ('title', 'description', 'github_url', 'live_demo_url')
  list_filter = ('created_at',)
  readonly_fields = ('created_at',)
  fieldsets = (
    (None, {
      'fields': ('title', 'description', 'thumbnail', 'github_url', 'live_demo_url')
    }),
    ('Meta', {
      'fields': ('created_by', 'created_at'),
    }),
  )

@admin.register(Update)
class ProjectUpdateAdmin(admin.ModelAdmin):
  list_display = ('project', 'title', 'created_at')
  search_fields = ('title', 'content')
  list_filter = ('created_at',)