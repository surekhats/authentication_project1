from django.contrib.auth import authenticate, logout
from django.shortcuts import render,redirect
from django.http import HttpResponse
from.forms import RegisterForm
from django.contrib.auth import authenticate, login


# Create your views here.
def home(request):
    return render(request,'home.html',)

def user_register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'user_register.html', {'form': form})

def login_page(request):
    if request.method == 'POST':
        username= request.POST.get('username')
        pswrd = request.POST.get('password')
        user=authenticate(request,username=username,password=pswrd)
        if user is not None:
            login(request, user)
            return redirect("home")
    else:
        return render(request, 'login.html')
    return render(request, 'login.html')

def LogOut(request):
    logout(request)
    return redirect("login")