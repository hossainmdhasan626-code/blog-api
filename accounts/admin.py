# ---Django---
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

# ---Model---
from .models import User

# Register your models here.


class CustomUserAdmin(UserAdmin):
    model = User
    list_display = (
        "username",
        "email",
        "is_staff",
        "is_active",
    )


admin.site.register(User, CustomUserAdmin)
