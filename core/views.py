from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def landing(request):
    return render(request, 'core/landing.html')

def login_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('contenido')
        else:
            error = 'Usuario o contraseña incorrectos'
    return render(request, 'core/login.html', {'error': error})

def logout_view(request):
    logout(request)
    return redirect('landing')

@login_required(login_url='login')
def contenido(request):
    return render(request, 'core/contenido.html')