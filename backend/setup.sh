
# Upgrade pip and install dependencies
pip install --upgrade pip
pip install django djangorestframework django-allauth requests psycopg2-binary PyJWT cryptography

# Create new Django project
django-admin startproject config .

# Create necessary apps
mkdir -p apps/users apps/pages apps/blogs
django-admin startapp users apps/users
django-admin startapp pages apps/pages
django-admin startapp blogs apps/blogs

# Create __init__.py for each app directory
touch apps/users/__init__.py
touch apps/pages/__init__.py
touch apps/blogs/__init__.py

# Define models for each app
cat <<EOT > apps/users/models.py
# File: backend/apps/users/models.py
# Folder: backend/apps/users/

from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='customuser_set',  # Updated related_name
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='customuser_set',  # Updated related_name
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions',
    )
EOT

cat <<EOT > apps/pages/models.py
# File: backend/apps/pages/models.py
# Folder: backend/apps/pages/

from django.db import models
from django.conf import settings

class Page(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=False)

    def __str__(self):
        return self.title
EOT

cat <<EOT > apps/blogs/models.py
# File: backend/apps/blogs/models.py
# Folder: backend/apps/blogs/

from django.db import models
from django.conf import settings

class Blog(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=False)

    def __str__(self):
        return self.title
EOT

# Register models in admin
cat <<EOT > apps/users/admin.py
# File: backend/apps/users/admin.py
# Folder: backend/apps/users/

from django.contrib import admin
from .models import CustomUser
from django.contrib.auth.admin import UserAdmin

admin.site.register(CustomUser, UserAdmin)
EOT

cat <<EOT > apps/pages/admin.py
# File: backend/apps/pages/admin.py
# Folder: backend/apps/pages/

from django.contrib import admin
from .models import Page

admin.site.register(Page)
EOT

cat <<EOT > apps/blogs/admin.py
# File: backend/apps/blogs/admin.py
# Folder: backend/apps/blogs/

from django.contrib import admin
from .models import Blog

admin.site.register(Blog)
EOT

# Update settings.py
cat <<EOT > config/settings.py
# File: backend/config/settings.py
# Folder: backend/config/

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-)^zqeg@03%ofd#f##f#2+cv9=1s0e13xs)8n2irim4(q=!&h+o'

DEBUG = True

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'allauth',
    'allauth.account',
    'allauth.socialaccount',
    'allauth.socialaccount.providers.google',
    'apps.users',
    'apps.pages',
    'apps.blogs',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_USER_MODEL = 'apps.users.CustomUser'

AUTHENTICATION_BACKENDS = (
    'django.contrib.auth.backends.ModelBackend',
    'allauth.account.auth_backends.AuthenticationBackend',
)

STATIC_URL = '/static/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
EOT

# Run migrations
python manage.py makemigrations users pages blogs
python manage.py migrate

# Create superuser
echo "Creating superuser..."
python manage.py createsuperuser

echo "Backend structure setup completed."