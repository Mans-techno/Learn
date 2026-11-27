from rest_framework.permissions import BasePermission, SAFE_METHODS
from .models import CustomUser


class IsTeacher(BasePermission):
    message = 'Only teachers can do this'
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated
                    and request.user.role == CustomUser.Role.TEACHER)


class IsStudent(BasePermission):
    message = 'Only student can do this'

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated
                    and request.user.role == CustomUser.Role.STUDENT)


class IsSuperUser(BasePermission):
    message = 'Only superuser can do this'

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_superuser)


class IsTeacherOrReadOnly(BasePermission):
    message = 'Only teachers can create or change'

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_authenticated
                    and request.user.role == CustomUser.Role.TEACHER)


class IsAuthorOrReadOnly(BasePermission):
    message = 'You are not the author'

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return obj.author == request.user
