"""Bookings views - test drive booking."""
from django import forms
from django.shortcuts import get_object_or_404
from django.views.generic import CreateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

from apps.bookings.models import TestDriveBooking
from apps.bookings.forms import TestDriveBookingForm
from apps.cars.models import Car
from apps.core.services import ActivityLogService


class TestDriveBookingCreateView(LoginRequiredMixin, CreateView):
    """Book a test drive for a car."""
    model = TestDriveBooking
    form_class = TestDriveBookingForm
    template_name = 'bookings/testdrive_booking.html'
    success_url = reverse_lazy('dashboard')

    def get_initial(self):
        initial = super().get_initial()
        car_id = self.kwargs.get('car_id')
        if car_id:
            initial['car'] = get_object_or_404(Car, pk=car_id)
        return initial

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        car_id = self.kwargs.get('car_id')
        if car_id:
            form.fields['car'].queryset = Car.objects.filter(pk=car_id)
            form.fields['car'].widget = forms.HiddenInput()
        return form

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        car_id = self.kwargs.get('car_id')
        if car_id:
            ctx['car'] = get_object_or_404(Car.objects.select_related('car_model__brand'), pk=car_id)
        return ctx

    def form_valid(self, form):
        form.instance.user = self.request.user
        if self.kwargs.get('car_id'):
            form.instance.car_id = self.kwargs['car_id']
        resp = super().form_valid(form)
        ActivityLogService.log(
            self.request.user, 'booking',
            'TestDriveBooking', self.object.id,
            request=self.request,
        )
        return resp


class MyBookingsListView(LoginRequiredMixin, ListView):
    """User's test drive bookings."""
    model = TestDriveBooking
    template_name = 'bookings/my_bookings.html'
    context_object_name = 'bookings'

    def get_queryset(self):
        return TestDriveBooking.objects.select_related('car__car_model__brand').filter(
            user=self.request.user
        ).order_by('-preferred_date', '-created_at')
