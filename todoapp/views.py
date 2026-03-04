from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from .models import Task

def home(request):
    return render(request, 'home.html')

def sign_in(request):
    if request.method=='POST':
        uname=request.POST.get('uname')
        email=request.POST.get('email')
        passw=request.POST.get('password')

        if User.objects.filter(email=email).exists():
            messages.error(request,"email already exists")
            return redirect('sign_in')
        user=User.objects.create_user(username=uname,email=email,password=passw)
        user.save()
        messages.success(request,"Registration successful")
        return redirect('user_login')
    return render(request,'sign_up.html')

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        passw = request.POST.get('password')
        user=authenticate(request,username=username,password=passw)

        if user is not None:
            login(request, user)
            messages.success(request,"login successful")
            return redirect('task_list')
        else:
            messages.error(request,"Invalid username or Password")
    return render(request,'user_login.html')



def details(request):
    users = User.objects.all()
    return render(request,'task_list.html',{'users':users})

def user_logout(request):
    logout(request)
    return redirect('user_login')



@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user)

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')  # ✅ MISSING LINE
        Task.objects.create(
            user=request.user,
            title=title,
            description=description
        )
        return redirect('task_list')

    return render(request, 'task_list.html', {'tasks': tasks})

@login_required
def mark_in_progress(request, task_id):
    task = Task.objects.get(id=task_id, user=request.user)
    task.status = 'progress'
    task.save()
    return redirect('task_list')


@login_required
def complete_task(request, task_id):
    task = Task.objects.get(id=task_id, user=request.user)
    task.status = 'completed'
    task.save()
    return redirect('task_list')

@login_required
def delete_task(request, task_id):
    task = Task.objects.get(id=task_id, user=request.user)
    task.delete()
    return redirect('task_list')

