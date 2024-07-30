# Folder: backend/apps/pages
# File: serializers.py

from rest_framework import serializers
from .models import Page
from media.models import Image

class PageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Page
        fields = '__all__'
        read_only_fields = ('author',)

    def validate(self, data):
        if self.instance:  # This is an update operation
            if 'title' in data and not data['title'].strip():
                raise serializers.ValidationError("Title cannot be empty.")
            if 'content' in data and not data['content'].strip():
                raise serializers.ValidationError("Content cannot be empty.")
        else:  # This is a create operation
            if 'title' not in data or not data['title'].strip():
                raise serializers.ValidationError("Title is required.")
            if 'content' not in data or not data['content'].strip():
                raise serializers.ValidationError("Content is required.")
        return data

class ImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Image
        fields = ('id', 'image', 'uploaded_at')