# Folder: backend/apps/pages
# File: urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PageViewSet, ImageUploadView

router = DefaultRouter()
router.register(r'pages', PageViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('upload/', ImageUploadView.as_view(), name='image-upload'),
]
