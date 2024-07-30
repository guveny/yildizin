# Folder: backend/apps/api
# File: serializers.py

from rest_framework import serializers
from pages.models import Page  # Adjust the import if your Page model is in a different location

class PageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Page
        fields = '__all__'
# Folder: backend/apps/api
# File: serializers.py

from rest_framework import serializers
from pages.models import Page

class PageSerializer(serializers.ModelSerializer):
    author = serializers.HiddenField(default=serializers.CurrentUserDefault())

    class Meta:
        model = Page
        fields = ['id', 'title', 'content', 'author', 'created_at', 'updated_at', 'published']
        read_only_fields = ['created_at', 'updated_at']
