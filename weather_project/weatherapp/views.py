
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
import requests
from datetime import datetime


# Create your views here.
API_KEY='e70a40e99ccb51573f48cfd03ba14122'




def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('/')

        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def home(request):
    if request.method == 'POST':
        city = request.POST.get('city') or "Delhi"
    else:
        city = "Delhi"
    
    weather_url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"

    res = requests.get(weather_url).json()
    daily_data = []
    seen_dates = set()

    for item in res['list']:
        date = item['dt_txt'].split(' ')[0]
        if date not in seen_dates:
            seen_dates.add(date)
            daily_data.append({
                'date': date,
                'temp': item['main']['temp'],
                'humidity': item['main']['humidity'],
                'heat_index': item['main']['feels_like'],
                'weather': item['weather'][0]['description'],
                'air_quality': 'Moderate'  # You may replace with real API
            })

    return render(request, 'index.html', {'weather_data': daily_data, 'city': city})


def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, 'register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return render(request, 'register.html')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Account created successfully. Please log in.")
        return redirect('login')

    return render(request, 'register.html')






































