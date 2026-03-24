from rest_framework.permissions import IsAdminUser
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .models import User, Permission, Role, RolePermission
from .permission import HasPermission
from .serializers import UserSerializer, PermissionSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.decorators import api_view, permission_classes

class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        password = request.data.get("password")
        password2 = request.data.get("password2")
        if password != password2:
            return Response({"error": "Passwords do not match"}, status=status.HTTP_400_BAD_REQUEST)

        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            refresh = RefreshToken.for_user(user)
            return Response({
                'user': serializer.data,
                'refresh': str(refresh),
                'access': str(refresh.access_token)
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class UpdateProfileView(APIView):
    def put(self, request):
        serializer = UserSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DeleteUserView(APIView):
    def delete(self, request):
        request.user.is_active = False
        request.user.save()
        return Response({"detail": "User deactivated"}, status=status.HTTP_204_NO_CONTENT)

class LogoutView(APIView):
    def post(self, request):
        return Response({"detail": "Logged out"}, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([HasPermission])
def mock_projects(request):
    mock_projects.required_permission = 'view_project'
    projects = [
        {"id": 1, "name": "Project A"},
        {"id": 2, "name": "Project B"}
    ]
    return Response(projects)

@api_view(['GET'])
@permission_classes([IsAdminUser])
def get_permissions(request):
    perms = Permission.objects.all()
    serializer = PermissionSerializer(perms, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAdminUser])
def set_role_permissions(request):
    role_id = request.data.get("role_id")
    permission_ids = request.data.get("permission_ids", [])

    if not role_id:
        return Response({"error": "role_id is required"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        role = Role.objects.get(id=role_id)
    except Role.DoesNotExist:
        return Response({"error": "Role not found"}, status=status.HTTP_404_NOT_FOUND)

    permissions = Permission.objects.filter(id__in=permission_ids)
    if not permissions.exists():
        return Response({"error": "No valid permissions found"}, status=status.HTTP_400_BAD_REQUEST)

    created_count = 0
    for perm in permissions:
        created = RolePermission.objects.get_or_create(role=role, permission=perm)
        if created:
            created_count += 1

    return Response({
        "message": f"{created_count} permissions assigned to role '{role.name}'"
    }, status=status.HTTP_200_OK)