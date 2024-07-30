# File: backend/apps/blogs/admin.py
# Folder: backend/apps/blogs/

from django.contrib import admin
from .models import Blog

admin.site.register(Blog)
