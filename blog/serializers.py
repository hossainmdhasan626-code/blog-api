# ---Drf---
from rest_framework import serializers
from rest_framework.exceptions import ValidationError

# ---Model---
from .models import Category, Comment, Post


# Checking whether the data received in the body consists only of empty space.
def check_is_it_space(value, field):
    if not value.strip():
        raise ValidationError(f"{field} can't be a space")
    return value


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "description", "is_active"]
        extra_kwargs = {"name": {"required": True}}

    def validate_name(self, value):
        # if not value.strip():
        #     raise ValidationError("Name can't be a space")
        # return value
        check_is_it_space(value=value, field="Name")
        return value


class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = [
            "id",
            "title",
            "content",
            "author",
            "category",
            "is_active",
            "created_at",
        ]
        extra_kwargs = {
            "author": {"read_only": True},
            "created_at": {"read_only": True},
            "is_active": {"read_only": True},
        }

    def validate_title(self, value):
        check_is_it_space(value=value, field="Title")
        return value

    def validate_content(self, value):
        check_is_it_space(value=value, field="Content")
        return value


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ["id", "content", "author", "post", "created_at"]
        extra_kwargs = {"author": {"read_only": True}, "post": {"read_only": True}}

    def validate_content(self, value):
        check_is_it_space(value=value, field="content")
        return value
