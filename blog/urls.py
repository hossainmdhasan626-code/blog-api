# ---Django---
from django.urls import path

# ---View---
from .views import CategoryAPIView, CategoryDetailAPIView

urlpatterns = [
    path("category/", CategoryAPIView.as_view(), name="category"),
    path(
        "category/<int:pk>/",
        CategoryDetailAPIView.as_view(),
        name="specific_category_get_patch_delete",
    ),
]
