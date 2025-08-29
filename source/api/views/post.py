from django.http import HttpResponse, HttpResponseNotAllowed
from django.shortcuts import get_object_or_404

from django.views.decorators.csrf import ensure_csrf_cookie

from rest_framework import status

from rest_framework.response import Response
from rest_framework.views import APIView

from rest_framework.viewsets import ModelViewSet

from accounts.models import InstagramUser
from api.serializers.post import PostsSerializer
from webapp.models import Post



@ensure_csrf_cookie
def get_token(request, *args, **kwargs):
    if request.method == 'GET':
        return HttpResponse()
    return HttpResponseNotAllowed('Only GET request are allowed')


class LogoutView(APIView):
    permission_classes = []
    def post(self, request, *args, **kwargs):
        user = request.user
        print(user)
        user.auth_token.delete()
        return Response({'status': 'deleted'})



class PostView(APIView):
    def post(self, request, *args, **kwargs):
        serializer = PostsSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = request.user
        print(user, user.id, type(user))
        author = get_object_or_404(InstagramUser, pk=user.id)
        print(author)
        serializer.save(author_id=author.pk)
        return Response(serializer.data)

    def put(self, request, pk, *args, **kwargs):
        print(pk, args, kwargs)
        post = get_object_or_404(Post, pk=pk)
        serializer = PostsSerializer(data=request.data, instance=post)
        serializer.is_valid(raise_exception=True)
        serializer.is_valid(raise_exception=True)
        user = request.user
        author = get_object_or_404(InstagramUser, pk=user.id)
        serializer.save(author_id=author.pk)
        return Response(serializer.data)


    def delete(self, request, pk, *args, **kwargs):
        post = get_object_or_404(Post, pk=pk)
        post.delete()
        return Response(status=204)









