# backend/apps/pages/models.py

from django.db import models
from django.conf import settings

class Page(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_published = models.BooleanField(default=False)
    menu_position = models.IntegerField(default=0)  # Changed from 'order' to 'menu_position'

    class Meta:
        ordering = ['menu_position', 'title']

    def __str__(self):
        return self.title