"""Reviews API."""
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action

from apps.reviews.models import Review
from apps.reviews.serializers import ReviewSerializer, ReviewCreateSerializer
from apps.reviews.repositories import ReviewRepository


class ReviewViewSet(viewsets.ModelViewSet):
    """
    GET /api/cars/{car_id}/reviews/ - reviews for a car (via car detail or list).
    POST /api/reviews/ - create/update my review for a car.
    GET /api/reviews/ - list my reviews (filter by car).
    """
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        if self.request.user.is_authenticated and self.action in ('list', 'retrieve', 'update', 'partial_update', 'destroy'):
            return Review.objects.select_related('user', 'car__car_model__brand').filter(user=self.request.user)
        return Review.objects.select_related('user', 'car__car_model__brand').filter(is_approved=True)

    def get_serializer_class(self):
        if self.action == 'create':
            return ReviewCreateSerializer
        return ReviewSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CarReviewViewSet(viewsets.ReadOnlyModelViewSet):
    """GET /api/cars/{car_id}/reviews/ - reviews for one car."""
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        from apps.reviews.models import Review
        car_id = self.kwargs.get('car_id')
        return Review.objects.select_related('user').filter(car_id=car_id, is_approved=True).order_by('-created_at')
