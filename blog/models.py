from django.conf import settings
from django.db import models


# Create your models here.
class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    last_update = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Category(TimeStampedModel):
    name = models.CharField(unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)


class Post(TimeStampedModel):
    title = models.CharField()
    description = models.TextField(blank=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    Category = models.ForeignKey(Category, on_delete=models.PROTECT, blank=True)
    is_active = models.BooleanField(default=True)
