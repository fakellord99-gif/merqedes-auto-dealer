"""Bookings API - test drive."""
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.bookings.models import TestDriveBooking
from apps.bookings.serializers import TestDriveBookingSerializer, TestDriveBookingCreateSerializer
from apps.bookings.repositories import TestDriveBookingRepository
from apps.core.services import ActivityLogService


class TestDriveBookingViewSet(viewsets.ModelViewSet):
    """
    GET /api/test-drive/ - my bookings.
    POST /api/test-drive/ - create booking.
    GET /api/test-drive/{id}/ - booking detail.
    """
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return TestDriveBookingRepository.get_user_bookings(self.request.user)

    def get_serializer_class(self):
        if self.action == 'create':
            return TestDriveBookingCreateSerializer
        return TestDriveBookingSerializer

    def perform_create(self, serializer):
        booking = serializer.save(user=self.request.user)
        ActivityLogService.log(
            self.request.user, 'booking',
            'TestDriveBooking', booking.id,
            message=f'Test drive booked for car {booking.car_id}',
            request=self.request,
        )
