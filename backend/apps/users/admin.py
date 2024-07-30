# File: backend/apps/users/admin.py
# Folder: backend/apps/users/

from django.contrib import admin
from .models import CustomUser
from django.contrib.auth.admin import UserAdmin

admin.site.register(CustomUser, UserAdmin)
