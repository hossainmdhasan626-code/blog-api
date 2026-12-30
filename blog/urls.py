# ---Django---
from django.urls import path

# ---View---
from .views import (
    CategoryAPIView,
    CategoryDetailAPIView,
    CommentAPIView,
    CommentDetailAPIView,
    PostAPIView,
    PostDetailAPIView,
)

urlpatterns = [
    # ---Categories---
    path("categories/", CategoryAPIView.as_view(), name="categories"),
    path(
        "categories/<int:pk>/",
        CategoryDetailAPIView.as_view(),
        name="specific_category_get_patch_delete",
    ),
    # ---Posts---
    path("posts/", PostAPIView.as_view(), name="posts"),
    path(
        "posts/<int:pk>/",
        PostDetailAPIView.as_view(),
        name="specific_post_get_patch_delete",
    ),
    # ---Comments---
    path("posts/<int:post_id>/comments/", CommentAPIView.as_view(), name="comments"),
    path(
        "posts/<int:post_id>/comments/<int:comment_id>/",
        CommentDetailAPIView.as_view(),
        name="specific_comment_patch_delete",
    ),
]
