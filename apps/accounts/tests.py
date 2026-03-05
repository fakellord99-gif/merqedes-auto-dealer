"""Accounts app tests - models, registration, login."""
import pytest
from django.urls import reverse
from rest_framework import status

from apps.accounts.models import User, Role, UserProfile


@pytest.mark.django_db
class TestRoleModel:
    def test_role_str(self):
        role = Role.objects.create(name=Role.RoleName.CUSTOMER, display_name='Customer')
        assert 'Customer' in str(role)


@pytest.mark.django_db
class TestUserModel:
    def test_create_user(self):
        role = Role.objects.get_or_create(name=Role.RoleName.CUSTOMER, defaults={'display_name': 'Customer'})[0]
        user = User.objects.create_user(email='u@test.com', password='pass', role=role)
        assert user.email == 'u@test.com'
        assert user.check_password('pass')
        assert user.role.name == Role.RoleName.CUSTOMER

    def test_user_profile_created(self, user):
        assert hasattr(user, 'profile')
        assert user.profile.user == user


@pytest.mark.django_db
class TestRegistrationAPI:
    def test_register_success(self, api_client):
        url = reverse('api_register')
        data = {
            'email': 'new@test.com',
            'password': 'securepass123',
            'password_confirm': 'securepass123',
            'first_name': 'Test',
        }
        response = api_client.post(url, data, format='json')
        assert response.status_code == status.HTTP_201_CREATED
        assert User.objects.filter(email='new@test.com').exists()

    def test_register_duplicate_email(self, api_client, user):
        url = reverse('api_register')
        data = {
            'email': user.email,
            'password': 'pass123456',
            'password_confirm': 'pass123456',
        }
        response = api_client.post(url, data, format='json')
        assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.django_db
class TestAuthAPI:
    def test_login_returns_tokens(self, api_client, user):
        url = reverse('token_obtain_pair')
        response = api_client.post(url, {'email': user.email, 'password': 'testpass123'}, format='json')
        assert response.status_code == status.HTTP_200_OK
        assert 'access' in response.data
        assert 'refresh' in response.data
