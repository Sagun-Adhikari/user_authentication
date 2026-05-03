from django.http import HttpResponse
from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
# Create your views here.
def LoginPage(request):
    if request.method == 'POST':
        username = request.POST.get('luser')
        password = request.POST.get('lpw')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return HttpResponse("Invalid username or password!!")
    return render(request, 'login.html')

def SignupPage(request):
    if request.method == 'POST':
        user = request.POST.get('username')
        email = request.POST.get('email')
        pass1 = request.POST.get('password')
        pass2 = request.POST.get('password2')
        if pass1 != pass2:
            return HttpResponse("Password and confirm password are not same!!")
        my_user = User.objects.create_user(user, email, pass1)
        my_user.save()
        return redirect('login')

        
    return render(request, 'signup.html')

def HomePage(request):
    return render(request, 'home.html')