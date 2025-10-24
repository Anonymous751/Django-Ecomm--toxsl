# apps.core/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import UserRegisterationForm, UserLoginForm
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views import View


def register_view(request):
    if request.method == 'POST':
        form = UserRegisterationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please login.")
            return redirect('login')
    else:
        form = UserRegisterationForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('username')  # field from form
            password = form.cleaned_data.get('password')
            
            # Authenticate using email backend
            user = authenticate(request, username=email, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome, {user.username}!")
                return redirect('dashboard')
            else:
                messages.error(request, "Invalid email or password.")
    else:
        form = UserLoginForm()
        
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, "Logged out successfully")
    return redirect('home')

def dashboard_view(request):
    return render(request, "accounts/dashboard.html")

class admin_settings_view(LoginRequiredMixin, UserPassesTestMixin, View):
    template_name = "accounts/settings.html"

    def test_func(self):
        # Only admin can access this page
        return self.request.user.is_staff

    def get(self, request):
        user = request.user
        context = {
            "user": user,
            "timezones": ["Asia/Kolkata", "UTC", "America/New_York"],  # example
            "languages": ["English", "French", "Spanish"],             # example
        }
        return render(request, self.template_name, context)