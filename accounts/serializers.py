# ---Drf---
from rest_framework import serializers
from rest_framework.exceptions import ValidationError

# ---Model---
from .models import User


class RegisterSerializer(serializers.ModelSerializer):
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["id", "username", "email", "password", "confirm_password"]
        extra_kwargs = {"password": {"write_only": True}, "email": {"required": True}}

    def create(self, validated_data):

        validated_data.pop("confirm_password")

        return User.objects.create_user(**validated_data)

    def validate(self, validated_data):

        password = validated_data.get("password")
        confirm_password = validated_data.get("confirm_password")

        if password != confirm_password:
            raise ValidationError(
                {"confirm_password": "Passwords do not match. Please try again."}
            )
        return validated_data
