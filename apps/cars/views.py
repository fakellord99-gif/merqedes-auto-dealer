"""
Cars views - catalog, car detail (presentation layer).
"""
from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.db.models import Q

from apps.cars.models import Car, CarBrand, CarCategory
from apps.cars.forms import CarFilterForm
from apps.cars.repositories import CarRepository


class CarListView(ListView):
    """Car catalog with filters."""
    model = Car
    template_name = 'cars/car_list.html'
    context_object_name = 'cars'
    paginate_by = 12

    def get_queryset(self):
        qs = CarRepository.get_queryset_optimized()
        form = CarFilterForm(self.request.GET or None)
        if form.is_valid():
            if form.cleaned_data.get('brand'):
                qs = qs.filter(car_model__brand=form.cleaned_data['brand'])
            if form.cleaned_data.get('category'):
                qs = qs.filter(car_model__category=form.cleaned_data['category'])
            if form.cleaned_data.get('min_price'):
                qs = qs.filter(price__gte=form.cleaned_data['min_price'])
            if form.cleaned_data.get('max_price'):
                qs = qs.filter(price__lte=form.cleaned_data['max_price'])
            search = form.cleaned_data.get('search')
            if search:
                qs = qs.filter(
                    Q(vin__icontains=search) |
                    Q(car_model__name__icontains=search) |
                    Q(car_model__brand__name__icontains=search) |
                    Q(description__icontains=search)
                )
        return qs.order_by('-created_at')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['filter_form'] = CarFilterForm(self.request.GET or None)
        return ctx


class CarDetailView(DetailView):
    """Single car detail page."""
    model = Car
    template_name = 'cars/car_detail.html'
    context_object_name = 'car'

    def get_queryset(self):
        return Car.objects.select_related('car_model__brand', 'car_model__category').prefetch_related(
            'images', 'specifications'
        )
