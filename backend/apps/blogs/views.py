# File: backend/apps/blogs/views.py

from rest_framework import viewsets
from .models import Blog
from .serializers import BlogSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Blog.objects.all()
        return Blog.objects.filter(is_published=True)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
