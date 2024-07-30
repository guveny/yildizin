# Folder: backend/apps/users/serializers.py
# File: serializers.py

from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Role

class CustomUserSerializer(serializers.ModelSerializer):
    role = serializers.StringRelatedField()
    
    class Meta:
        model = get_user_model()
        fields = ('id', 'username', 'email', 'is_staff', 'is_active', 'date_joined', 'last_login', 'role')

class CreateUserSerializer(serializers.ModelSerializer):
    role_id = serializers.PrimaryKeyRelatedField(queryset=Role.objects.all(), source='role', write_only=True)

    class Meta:
        model = get_user_model()
        fields = ('id', 'username', 'password', 'email', 'is_staff', 'is_active', 'role_id')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = get_user_model().objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data['email'],
            is_staff=validated_data.get('is_staff', False),
            is_active=validated_data.get('is_active', True),
            role=validated_data['role']
        )
        return user

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = '__all__'
