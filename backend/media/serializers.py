# backend/media/serializers.py
from rest_framework import serializers
from .models import Image
from django.conf import settings

class ImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = Image
        fields = ('id', 'image', 'image_url', 'uploaded_at')

    def get_image_url(self, obj):
        if obj.image:
            return self.context['request'].build_absolute_uri(obj.image.url)
        return None