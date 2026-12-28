from django.conf import settings
from django.db import models


# Create your models here.
class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    last_update = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Category(TimeStampedModel):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(max_length=300, blank=True)
    is_active = models.BooleanField(default=True)


class Post(TimeStampedModel):
    title = models.CharField(
        max_length=100,
    )
    content = models.TextField()
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="posts"
    )
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, blank=True, null=True, related_name="posts"
    )
    is_active = models.BooleanField(default=True)


class Comment(TimeStampedModel):
    content = models.TextField()
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="comments"
    )
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    is_active = models.BooleanField(default=True)
