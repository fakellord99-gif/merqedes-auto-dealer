"""Bookings repository - TestDriveBooking data access."""
from django.utils import timezone


class TestDriveBookingRepository:
    @staticmethod
    def get_user_bookings(user):
        from apps.bookings.models import TestDriveBooking
        return TestDriveBooking.objects.select_related('car__car_model__brand').filter(
            user=user
        ).order_by('-preferred_date', '-created_at')

    @staticmethod
    def create(user, car, preferred_date, preferred_time, notes=''):
        from apps.bookings.models import TestDriveBooking
        return TestDriveBooking.objects.create(
            user=user,
            car=car,
            preferred_date=preferred_date,
            preferred_time=preferred_time,
            notes=notes,
        )

    @staticmethod
    def get_upcoming_for_car(car, from_date=None):
        from apps.bookings.models import TestDriveBooking
        from_date = from_date or timezone.now().date()
        return TestDriveBooking.objects.filter(
            car=car,
            preferred_date__gte=from_date,
            status__in=('pending', 'confirmed'),
        ).order_by('preferred_date', 'preferred_time')
