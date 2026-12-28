# ---Django---
from django.urls import path

# ---View---
from .views import (
    CategoryAPIView,
    CategoryDetailAPIView,
    PostAPIView,
    PostDetailAPIView,
)

urlpatterns = [
    path("categorys/", CategoryAPIView.as_view(), name="category"),
    path(
        "categorys/<int:pk>/",
        CategoryDetailAPIView.as_view(),
        name="specific_category_get_patch_delete",
    ),
    path("posts/", PostAPIView.as_view(), name="posts"),
    path(
        "posts/<int:pk>/",
        PostDetailAPIView.as_view(),
        name="specific_post_get_patch_delete",
    ),
]
