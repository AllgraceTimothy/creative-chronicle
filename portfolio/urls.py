from django.urls import path
from . import views

urlpatterns = [
  path('', views.home, name='home'),
  path('login/', views.login_view, name='login'),
  path('logout/', views.logout_view, name='logout'),
  path('about/', views.about, name='about'),
  path('profile/<int:user_id>/', views.profile, name='profile'),
  path('edit-profile/', views.edit_profile, name='edit_profile'),
  path('project/<int:project_id>/', views.project_detail, name='project-detail'),
  path('add-project/', views.add_project, name='add-project'),
  path('project/<int:project_id>/edit/', views.edit_project, name='edit_project'),
  path('add-update/<int:project_id>/', views.add_update, name='add-update'),
]
