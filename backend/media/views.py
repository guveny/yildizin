# Folder: backend/media
# File: views.py

import logging
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import IsAuthenticated
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from .models import Image
from .serializers import ImageSerializer
import logging

class ImageUploadView(APIView):
    parser_classes = (MultiPartParser, FormParser)
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        logging.info(f"Received image upload request: {request.FILES}")
        image_file = request.FILES.get('image')
        if not image_file:
            return Response({'error': 'No image file provided'}, status=status.HTTP_400_BAD_REQUEST)

        # Save the file
        file_name = default_storage.save(f'images/{image_file.name}', ContentFile(image_file.read()))
        file_url = default_storage.url(file_name)

        # Create and save the Image instance
        image_instance = Image.objects.create(image=file_name)

        # Serialize the instance
        serializer = ImageSerializer(image_instance, context={'request': request})

        logging.info(f"Image saved: {file_url}")
        logging.info(f"Serializer data: {serializer.data}")

        return Response(serializer.data, status=status.HTTP_201_CREATED)