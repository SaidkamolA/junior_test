import os
import django


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "my_auth_project.settings")
django.setup()

from auth_system.models import Role, Permission, UserRole
from django.contrib.auth import get_user_model

User = get_user_model()


admin_role, created = Role.objects.get_or_create(name="Admin")
user_role, created = Role.objects.get_or_create(name="User")


view_project, created = Permission.objects.get_or_create(code="view_project", defaults={"description": "Can view projects"})
edit_project, created = Permission.objects.get_or_create(code="edit_project", defaults={"description": "Can edit projects"})

try:
    admin_user = User.objects.get(email="s@exaple.com")
    UserRole.objects.get_or_create(user=admin_user, role=admin_role)
    print(f"Роль '{admin_role.name}' назначена пользователю {admin_user.email}")
except User.DoesNotExist:
    print("Суперпользователь с email admin@example.com не найден. Создай его через manage.py createsuperuser.")