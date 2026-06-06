from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Post, Comment

@login_required(login_url='login')
def home(request):
    if request.method == 'POST':
        if 'comment_text' in request.POST:
            text = request.POST.get('comment_text')
            post_id = request.POST.get('post_id')
            if text and post_id:
                post_instance = Post.objects.get(id=post_id)
                # Uses the actual logged-in user automatically!
                Comment.objects.create(target_post=post_instance, author=request.user, text=text)
                return redirect('home')
        else:
            content = request.POST.get('content')
            if content:
                # Uses the actual logged-in user automatically!
                Post.objects.create(author=request.user, content=content)
                return redirect('home')

    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'posts': posts})

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')