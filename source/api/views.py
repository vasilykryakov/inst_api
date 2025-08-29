from http import HTTPMethod

from django.http import JsonResponse
from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.generics import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.models import InstagramUser
from api.srlz import PostSerializer
from webapp.models import Post


# Create your views here.


class LogoutView(APIView):
    def post(self, request, *args, **kwargs):
        user = request.user
        if user.is_authenticated:
            user.auth_token.delete()
            return Response({"status": "deleted"})
        return Response({"status": "not logged in"})


class PostView(APIView):
    def get(self, request, *args, **kwargs):
        print()
        if kwargs.get('pk'):
            post = get_object_or_404(Post, pk=kwargs.get('pk'))
            serializer = PostSerializer(post)
        else:
            post = Post.objects.all()
            serializer = PostSerializer(post, many=True)
        return Response(serializer.data, status=200)

    def post(self, request, *args, **kwargs):
        serializer = PostSerializer(data=request.data)
        if serializer.is_valid():
            user = request.user
            author = get_object_or_404(InstagramUser, pk=user.pk)
            serializer.save(author=author)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


    def put(self, request, *args, **kwargs):
        post = get_object_or_404(Post, pk=kwargs.get('pk'))
        serializer = PostSerializer(data=request.data, instance=post)
        if serializer.is_valid():
            user = request.user
            author = get_object_or_404(InstagramUser, pk=user.pk)
            serializer.save(author=author)
            return Response(serializer.data, status=200)


    def delete(self, request, pk, *args, **kwargs):
        post = get_object_or_404(Post, pk=pk)
        post.delete()
        return Response(status=204)



class LikeView(APIView):
    def get(self, request, pk):
        post = get_object_or_404(Post, pk=pk)
        if request.user in post.likes.all():
            post.likes.remove(request.user)
            post.like_count -= 1
        else:
            post.likes.add(request.user)
            post.like_count += 1
        post.save()
        return Response(status=status.HTTP_200_OK)






