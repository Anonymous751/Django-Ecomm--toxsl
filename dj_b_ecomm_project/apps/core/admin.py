from django.contrib import admin
from apps.accounts.models import CustomUser
from django.contrib.auth.admin import UserAdmin


# Register your models here.

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ('username', 'email', 'is_staff', 'is_active')