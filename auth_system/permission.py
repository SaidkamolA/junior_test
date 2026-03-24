from rest_framework import permissions
from .models import UserRole, RolePermission

class HasPermission(permissions.BasePermission):
    def has_permission(self, request, view):
        required_perm = getattr(view, 'required_permission', None)
        if not required_perm:
            return True
        if not request.user.is_authenticated:
            return False
        roles = UserRole.objects.filter(user=request.user).values_list('role', flat=True)
        perms = RolePermission.objects.filter(role__in=roles, permission__code=required_perm)
        return perms.exists()