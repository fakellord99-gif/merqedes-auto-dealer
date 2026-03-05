"""
Cars repositories - data access with select_related/prefetch_related.
"""
from django.db.models import Q


class CarRepository:
    """Repository for Car and related models."""

    @staticmethod
    def get_queryset_optimized():
        from apps.cars.models import Car, CarImage, CarSpecification
        return Car.objects.select_related(
            'car_model__brand',
            'car_model__category',
        ).prefetch_related(
            'images',
            'specifications',
        ).filter(status=Car.Status.AVAILABLE)

    @staticmethod
    def get_by_id(car_id):
        from apps.cars.models import Car
        return Car.objects.select_related(
            'car_model__brand',
            'car_model__category',
        ).prefetch_related(
            'images',
            'specifications',
        ).filter(pk=car_id).first()

    @staticmethod
    def filter_cars(brand=None, category=None, min_price=None, max_price=None, year_min=None, year_max=None, search=None):
        qs = CarRepository.get_queryset_optimized()
        if brand:
            qs = qs.filter(car_model__brand_id=brand)
        if category:
            qs = qs.filter(car_model__category_id=category)
        if min_price is not None:
            qs = qs.filter(price__gte=min_price)
        if max_price is not None:
            qs = qs.filter(price__lte=max_price)
        if year_min is not None:
            qs = qs.filter(year__gte=year_min)
        if year_max is not None:
            qs = qs.filter(year__lte=year_max)
        if search:
            qs = qs.filter(
                Q(vin__icontains=search) |
                Q(car_model__name__icontains=search) |
                Q(car_model__brand__name__icontains=search) |
                Q(description__icontains=search)
            )
        return qs


class CarBrandRepository:
    @staticmethod
    def get_all():
        from apps.cars.models import CarBrand
        return CarBrand.objects.all().order_by('name')


class CarCategoryRepository:
    @staticmethod
    def get_all():
        from apps.cars.models import CarCategory
        return CarCategory.objects.all().order_by('name')
