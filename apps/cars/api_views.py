"""
Cars API views - list, detail, filter, favorites.
"""
from django.db.models import Q
from rest_framework import viewsets, filters, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated

from apps.cars.models import CarBrand, CarCategory, Car, FavoriteCar
from apps.cars.serializers import (
    CarBrandSerializer,
    CarCategorySerializer,
    CarListSerializer,
    CarDetailSerializer,
    FavoriteCarSerializer,
)
from apps.cars.repositories import CarRepository, CarBrandRepository, CarCategoryRepository
from apps.core.services import ActivityLogService


class CarBrandViewSet(viewsets.ReadOnlyModelViewSet):
    """GET /api/brands/ - list brands."""
    queryset = CarBrand.objects.all()
    serializer_class = CarBrandSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class CarCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """GET /api/categories/ - list categories."""
    queryset = CarCategory.objects.all()
    serializer_class = CarCategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class CarViewSet(viewsets.ReadOnlyModelViewSet):
    """
    GET /api/cars/ - list cars (filter by brand, category, price, year, search).
    GET /api/cars/{id}/ - car detail.
    """
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['vin', 'car_model__name', 'car_model__brand__name', 'description']
    ordering_fields = ['price', 'year', 'mileage', 'created_at']
    ordering = ['-created_at']

    def get_queryset(self):
        qs = CarRepository.get_queryset_optimized()
        brand = self.request.query_params.get('brand')
        category = self.request.query_params.get('category')
        min_price = self.request.query_params.get('min_price')
        max_price = self.request.query_params.get('max_price')
        year_min = self.request.query_params.get('year_min')
        year_max = self.request.query_params.get('year_max')
        search = self.request.query_params.get('search')
        if brand:
            qs = qs.filter(car_model__brand_id=brand)
        if category:
            qs = qs.filter(car_model__category_id=category)
        if min_price:
            qs = qs.filter(price__gte=min_price)
        if max_price:
            qs = qs.filter(price__lte=max_price)
        if year_min:
            qs = qs.filter(year__gte=year_min)
        if year_max:
            qs = qs.filter(year__lte=year_max)
        if search:
            qs = qs.filter(
                Q(vin__icontains=search) |
                Q(car_model__name__icontains=search) |
                Q(car_model__brand__name__icontains=search) |
                Q(description__icontains=search)
            )
        return qs

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return CarDetailSerializer
        return CarListSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = CarRepository.get_by_id(kwargs.get('pk'))
        if not instance:
            return Response({'detail': 'Not found.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = CarDetailSerializer(instance, context={'request': request})
        if request.user.is_authenticated:
            ActivityLogService.log(request.user, 'view', 'Car', instance.id, request=request)
        return Response(serializer.data)


class FavoriteCarViewSet(viewsets.ModelViewSet):
    """
    GET /api/favorites/ - list user favorites.
    POST /api/favorites/ - add favorite (body: car_id).
    DELETE /api/favorites/{id}/ - remove favorite.
    """
    serializer_class = FavoriteCarSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return FavoriteCar.objects.select_related('car__car_model__brand').filter(user=self.request.user)

    def create(self, request, *args, **kwargs):
        car_id = request.data.get('car_id') or request.data.get('car')
        if not car_id:
            return Response({'car_id': 'This field is required.'}, status=status.HTTP_400_BAD_REQUEST)
        car = Car.objects.filter(pk=car_id).first()
        if not car:
            return Response({'detail': 'Car not found.'}, status=status.HTTP_404_NOT_FOUND)
        fav, created = FavoriteCar.objects.get_or_create(user=request.user, car=car)
        serializer = self.get_serializer(fav)
        return Response(serializer.data, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)
