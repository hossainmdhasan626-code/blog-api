# ---Django---
from django.shortcuts import get_object_or_404

# ---Drf---
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework.views import APIView

# ---Model---
from .models import Category

# ---Serializer---
from .serializers import CategorySerializer


# Create your views here.
class CategoryAPIView(APIView):
    def get_permissions(self):

        if self.request.method == "GET":
            return [AllowAny()]
        else:
            return [IsAdminUser()]

    def get(self, request):

        query = Category.objects.filter(is_active=True)
        serializer = CategorySerializer(instance=query, many=True)

        return Response(
            {
                "message": "All category have been successfully retrieved.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    def post(self, request):

        data = request.data

        serializer = CategorySerializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"message": "Category created successfully.", "data": serializer.data},
            status=status.HTTP_201_CREATED,
        )


class CategoryDetailAPIView(APIView):
    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        else:
            return [IsAdminUser()]

    def get(self, request, pk):

        query = get_object_or_404(Category, id=pk, is_active=True)

        serializer = CategorySerializer(instance=query)

        return Response(
            {
                "message": "Category has been successfully retrieved.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    def patch(self, request, pk):

        query = get_object_or_404(Category, id=pk, is_active=True)

        serializer = CategorySerializer(query, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            {"message": "Category updated successfully.", "data": serializer.data},
            status=status.HTTP_200_OK,
        )

    def delete(self, request, pk):

        query = get_object_or_404(Category, id=pk, is_active=True)
        query.is_active = False
        query.save()

        return Response(
            status=status.HTTP_204_NO_CONTENT,
        )
