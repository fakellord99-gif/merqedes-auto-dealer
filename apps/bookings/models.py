"""
Bookings app - TestDriveBooking.
"""
from django.db import models
from django.conf import settings


class TestDriveBooking(models.Model):
    """Test drive booking for a car."""
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        CONFIRMED = 'confirmed', 'Confirmed'
        COMPLETED = 'completed', 'Completed'
        CANCELLED = 'cancelled', 'Cancelled'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='test_drive_bookings',
        db_index=True
    )
    car = models.ForeignKey(
        'cars.Car',
        on_delete=models.CASCADE,
        related_name='test_drive_bookings',
        db_index=True
    )
    preferred_date = models.DateField(db_index=True)
    preferred_time = models.TimeField()
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        db_index=True
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'bookings_testdrivebooking'
        verbose_name = 'Test Drive Booking'
        verbose_name_plural = 'Test Drive Bookings'
        ordering = ['-preferred_date', '-created_at']
        indexes = [
            models.Index(fields=['status', 'preferred_date']),
        ]

    def __str__(self):
        return f"Test drive {self.car} by {self.user} on {self.preferred_date}"
