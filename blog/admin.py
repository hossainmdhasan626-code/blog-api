from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

# ---Model---
from .models import Category, Post


# Register your models here.
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "description", "author", "category", "is_active")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description", "is_active")
