"""Bookings API serializers."""
from rest_framework import serializers
from apps.bookings.models import TestDriveBooking
from apps.cars.serializers import CarListSerializer


class TestDriveBookingSerializer(serializers.ModelSerializer):
    car = CarListSerializer(read_only=True)

    class Meta:
        model = TestDriveBooking
        fields = (
            'id', 'car', 'preferred_date', 'preferred_time', 'status',
            'notes', 'created_at', 'updated_at',
        )
        read_only_fields = ('status', 'created_at', 'updated_at')


class TestDriveBookingCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = TestDriveBooking
        fields = ('car', 'preferred_date', 'preferred_time', 'notes')

    def validate_car(self, value):
        if value.status != 'available':
            raise serializers.ValidationError('This car is not available for test drive.')
        return value
