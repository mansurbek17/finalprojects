# app_name/permissions.py
from rest_framework.permissions import BasePermission

class TeacherPermission(BasePermission):
    """
    Faqat is_teacher=True bo‘lgan foydalanuvchilarga ruxsat beradi
    """
    def has_permission(self, request, view):
        print(">>> Permission tekshirildi:", request.user, request.user.is_authenticated)
        print(">>> is_teacher:", getattr(request.user, "is_teacher", None))
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.is_teacher 
        )

class AdminPermission(BasePermission):
    """
    Faqat is_staff=True bo‘lgan foydalanuvchilarga ruxsat beradi
    """
    def has_permission(self, request, view):
        print(">>> Permission tekshirildi:", request.user, request.user.is_authenticated)
        print(">>> is_staff:", getattr(request.user, "is_staff", None))
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.is_staff 
        )