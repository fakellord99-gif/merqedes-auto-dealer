"""
Accounts API views - registration, JWT, profile.
"""
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import get_user_model

from apps.accounts.serializers import RegisterSerializer, UserSerializer, UserProfileSerializer
from apps.core.services import ActivityLogService

User = get_user_model()


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Add user info to JWT response and log login."""
    def validate(self, attrs):
        data = super().validate(attrs)
        data['user'] = UserSerializer(self.user).data
        # Log after we have authenticated user (request.user may still be anonymous here)
        if self.user and self.context.get('request'):
            ActivityLogService.log(
                self.user, 'login',
                message='API login',
                request=self.context['request'],
            )
        return data


class JWTLoginView(TokenObtainPairView):
    """POST /api/auth/login/ - returns JWT + user."""
    serializer_class = CustomTokenObtainPairSerializer
    permission_classes = [AllowAny]


class RegisterAPIView(generics.CreateAPIView):
    """POST /api/auth/register/ - create customer account."""
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class ProfileAPIView(generics.RetrieveUpdateAPIView):
    """GET/PATCH /api/me/ - current user profile."""
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
