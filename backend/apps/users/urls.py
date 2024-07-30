# Folder: backend/apps/users/urls.py
# File: urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CustomUserViewSet, CreateUserViewSet, RoleViewSet, LoginView, current_user

router = DefaultRouter()
router.register(r'users', CustomUserViewSet, basename='customuser')
router.register(r'create-user', CreateUserViewSet, basename='createuser')
router.register(r'roles', RoleViewSet, basename='role')

urlpatterns = [
    path('', include(router.urls)),
    path('login/', LoginView.as_view(), name='login'),
    path('me/', current_user, name='current_user'),
]

