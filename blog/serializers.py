# ---Drf---
from rest_framework import serializers
from rest_framework.exceptions import ValidationError

# ---Model---
from .models import Category, Post


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "description", "is_active"]
        extra_kwargs = {"name": {"required": True}}

    def validate_name(self, value):
        if not value.strip():
            raise ValidationError("Name can't be a space")
        return value
