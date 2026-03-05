"""Pytest configuration and fixtures."""
import os
import pytest
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
os.environ.setdefault('USE_SQLITE', '1')


@pytest.fixture
def api_client():
    from rest_framework.test import APIClient
    return APIClient()


@pytest.fixture
def user(db):
    from apps.accounts.models import User, UserProfile
    from apps.accounts.models import Role
    role, _ = Role.objects.get_or_create(name=Role.RoleName.CUSTOMER, defaults={'display_name': 'Customer'})
    user = User.objects.create_user(email='test@example.com', password='testpass123', role=role)
    UserProfile.objects.get_or_create(user=user)
    return user


@pytest.fixture
def car(db):
    from apps.cars.models import CarBrand, CarModel, CarCategory, Car
    brand, _ = CarBrand.objects.get_or_create(name='Mercedes', defaults={'country': 'Germany'})
    cat, _ = CarCategory.objects.get_or_create(name='Sedan', defaults={'slug': 'sedan'})
    model, _ = CarModel.objects.get_or_create(brand=brand, name='E-Class', defaults={'category': cat})
    return Car.objects.create(
        car_model=model,
        vin='WDD1234567890123',
        year=2022,
        price=50000,
        mileage=0,
        status=Car.Status.AVAILABLE,
    )
