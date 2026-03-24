from django.urls import path
from .views import RegisterView, UpdateProfileView, DeleteUserView, LogoutView, mock_projects, get_permissions, \
    set_role_permissions
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/update/', UpdateProfileView.as_view(), name='profile_update'),
    path('profile/delete/', DeleteUserView.as_view(), name='profile_delete'),
    path('mock/projects/', mock_projects, name='mock_projects'),
    path('admin/permissions/', get_permissions, name='get_permissions'),
    path('admin/role-permissions/', set_role_permissions, name='set_role_permissions'),
]