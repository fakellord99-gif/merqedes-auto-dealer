"""Example tests for project models."""
import pytest
from django.db import IntegrityError
from apps.cars.models import CarCategory, CarBrand


@pytest.mark.django_db
class TestCarCategoryModel:
    """Tests for CarCategory model."""

    def test_create_car_category(self):
        category = CarCategory.objects.create(
            name='Sedan',
            slug='sedan',
            description='Sedan cars',
        )
        assert category.id is not None
        assert category.name == 'Sedan'
        assert category.slug == 'sedan'
        assert str(category) == 'Sedan'

    def test_car_category_unique_slug(self):
        CarCategory.objects.create(name='SUV', slug='suv')
        with pytest.raises(IntegrityError):
            CarCategory.objects.create(name='SUV 2', slug='suv')


@pytest.mark.django_db
class TestCarBrandModel:
    """Tests for CarBrand model."""

    def test_create_car_brand(self):
        brand = CarBrand.objects.create(name='Mercedes', country='Germany')
        assert brand.id is not None
        assert brand.name == 'Mercedes'
        assert str(brand) == 'Mercedes'
