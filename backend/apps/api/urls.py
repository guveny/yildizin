# Folder: backend/apps/api
# File: urls.py

from django.urls import path
from .views import page_list

urlpatterns = [
    path('pages/', page_list, name='page-list'),
]
