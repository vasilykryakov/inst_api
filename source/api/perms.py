from rest_framework import permissions
from rest_framework.decorators import action


class Permission(permissions.BasePermission):

    def has_object_permission(self, request, view, obj):
        print( view, obj)
        if request.method == "PUT" or request.method == "PATCH" or request.method == "DELETE":
            user = request.user
            if obj.author_id == user.id:
                return True
            else:
                return False
        if request.method == "GET":
            return True




