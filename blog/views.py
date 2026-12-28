# ---Django---
from django.shortcuts import get_object_or_404

# ---Drf---
from rest_framework import status
from rest_framework.exceptions import NotFound
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

# ---Model---
from .models import Category, Comment, Post

# ---Serializer---
from .serializers import CategorySerializer, CommentSerializer, PostSerializer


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


class PostAPIView(APIView):
    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        else:
            return [IsAuthenticated()]

    def get(self, request):

        query = Post.objects.filter(is_active=True).select_related("author", "category")
        serializer = PostSerializer(instance=query, many=True)
        return Response(
            {
                "message": "All posts have been successfully retrieved.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    def post(self, request):

        data = request.data
        serializer = PostSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save(author=request.user)
        return Response(
            {"message": "Post created successfully.", "data": serializer.data},
            status=status.HTTP_201_CREATED,
        )


class PostDetailAPIView(APIView):
    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        else:
            return [IsAuthenticated()]

    def get(self, request, pk):

        query = get_object_or_404(
            Post.objects.select_related("author", "category"), id=pk, is_active=True
        )
        serializer = PostSerializer(instance=query)
        return Response(
            {
                "message": "Posts have been successfully retrieved.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    def patch(self, request, pk):

        query = get_object_or_404(
            Post.objects.select_related("author", "category"),
            id=pk,
            is_active=True,
            author=request.user,
        )

        serializer = PostSerializer(query, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"message": "Post updated successfully.", "data": serializer.data},
            status=status.HTTP_200_OK,
        )

    def delete(self, request, pk):

        query = get_object_or_404(Post, id=pk, author=request.user, is_active=True)
        query.is_active = False
        query.save()
        return Response(
            status=status.HTTP_204_NO_CONTENT,
        )


class CommentAPIView(APIView):
    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        else:
            return [IsAuthenticated()]

    def get(self, request, post_id):

        post_query = get_object_or_404(Post, id=post_id, is_active=True)
        comment_query = post_query.comments.filter(is_active=True)
        serializer = CommentSerializer(instance=comment_query, many=True)
        return Response(
            {
                "message": "All comments have been successfully retrieved.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    def post(self, request, post_id):

        post_query = get_object_or_404(Post, id=post_id, is_active=True)
        serializer = CommentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(author=request.user, post=post_query)
        return Response(
            {"message": "Comment created successfully.", "data": serializer.data},
            status=status.HTTP_201_CREATED,
        )


class CommentDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, post_id, comment_id):

        post_query = get_object_or_404(
            Post, id=post_id, author=request.user, is_active=True
        )
        comment_query = get_object_or_404(
            post_query.comments, id=comment_id, author=request.user, is_active=True
        )
        serializer = CommentSerializer(comment_query, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"message": "Comment updated successfully.", "data": serializer.data},
            status=status.HTTP_200_OK,
        )

    def delete(self, request, post_id, comment_id):

        post_query = get_object_or_404(
            Post, id=post_id, author=request.user, is_active=True
        )
        comment_query = get_object_or_404(
            post_query.comments, id=comment_id, author=request.user, is_active=True
        )
        comment_query.is_active = False
        comment_query.save()
        return Response(
            status=status.HTTP_204_NO_CONTENT,
        )
