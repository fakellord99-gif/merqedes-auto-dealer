"""Test drive booking form."""
from django import forms
from django.core.exceptions import ValidationError
from apps.bookings.models import TestDriveBooking
from apps.cars.models import Car


class TestDriveBookingForm(forms.ModelForm):
    class Meta:
        model = TestDriveBooking
        fields = ('car', 'preferred_date', 'preferred_time', 'notes')
        widgets = {
            'car': forms.HiddenInput(),
            'preferred_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'preferred_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def clean_car(self):
        car = self.cleaned_data.get('car')
        if car and car.status != Car.Status.AVAILABLE:
            raise ValidationError('This car is not available for test drive.')
        return car
