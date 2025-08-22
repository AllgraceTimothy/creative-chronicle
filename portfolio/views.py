from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from .models import Project, Update, CustomUser
from .forms import ProjectForm, ProjectUpdateForm, UpdateProfileForm
from django.contrib.auth import logout, authenticate, login
from django.contrib import messages
from django.urls import reverse

def home(request):
  projects = Project.objects.all().order_by('-created_at')
  return render(request, 'portfolio/home.html', {'projects': projects})

def about(request):
  return render(request, 'portfolio/about.html')

def project_detail(request, project_id):
  project = get_object_or_404(Project, id=project_id)
  return render(request, 'portfolio/project_detail.html', {'project': project})

def login_view(request):
  if request.user.is_authenticated:
    return redirect('home')
  
  if request.method == 'POST':
    username = request.POST.get('username')
    password = request.POST.get('password')

    user = authenticate(request, username=username, password=password)

    if user is not None:
      login(request, user)
      messages.success(request, f'Welcome back, {user.username}')
      return redirect('home')
    else:
      messages.error(request, 'Invalid Username or Password.')
  
  return render(request, 'portfolio/login.html')

def logout_view(request):
  logout(request)
  messages.success(request, "You've been logged out successfully.")
  return redirect('home')

def profile(request, user_id):
  profile_user = get_object_or_404(CustomUser, id=user_id)
  return render(request, 'portfolio/profile.html', {'profile_user': profile_user})

@login_required
def edit_profile(request):
  if request.method == 'POST':
    form = UpdateProfileForm(request.POST, request.FILES, instance=request.user)
    if form.is_valid():
      form.save()
      return redirect(reverse('profile', args=[request.user.id]))
  else:
    form = UpdateProfileForm(instance=request.user)

  return render(request, 'portfolio/edit_profile.html', {'form': form})

@login_required
def add_project(request):
  if request.method == 'POST':
    form = ProjectForm(request.POST, request.FILES)
    if form.is_valid():
      project = form.save(commit=False)
      project.created_by = request.user
      project.save()
  
  else:
    form = ProjectForm()
  return render(request, 'portfolio/add_project.html', {'form': form})

@login_required
def edit_project(request, project_id):
  project = get_object_or_404(Project, id=project_id)

  # Only allow editing by creator
  if project.created_by != request.user:
    return redirect('home')

  if request.method == 'POST':
    form = ProjectForm(request.POST, request.FILES, instance=project)
    if form.is_valid():
      form.save()
      return redirect('project-detail', project_id=project_id)
  else:
    form = ProjectForm(instance=project)

  return render(request, 'portfolio/add_project.html', {
    'form': form,
    'editing': True,
  })

@login_required
def add_update(request, project_id):
  project = get_object_or_404(Project, pk=project_id, created_by=request.user)

  if request.method == 'POST':
    form = ProjectUpdateForm(request.POST, request.FILES)
    if form.is_valid():
      update = form.save(commit=False)
      update.project = project
      update.save()
      return redirect('project-detail', project_id=project.id)
  else:
    form = ProjectUpdateForm()

  return render(request, 'portfolio/add_update.html', {'form': form, 'project': project})

@login_required
def edit_update(request, update_id):
  update = get_object_or_404(Update, id=update_id)
  
  # Ensure only the creator of the project can edit
  if update.project.created_by != request.user:
    return HttpResponseForbidden("You are not allowed to edit this update.")
  
  if request.method == 'POST':
    form = ProjectUpdateForm(request.POST, request.FILES, instance=update)
    if form.is_valid():
      form.save()
      return redirect('project-detail', project_id=update.project.id)
  else:
    form = ProjectUpdateForm(instance=update)
  
  return render(request, 'portfolio/add_update.html', {'form': form, 'project': update.project})


@login_required
def delete_update(request, update_id):
  update = get_object_or_404(Update, id=update_id)

  if update.project.created_by != request.user:
    return HttpResponseForbidden("You are not allowed to delete this update.")

  if request.method == 'POST':
    project_id = update.project.id
    update.delete()
    return redirect('project_detail', pk=project_id)

  #return render(request, 'portfolio/confirm_delete.html', {'update': update})
