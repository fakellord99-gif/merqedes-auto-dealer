"""Car filter form for catalog."""
from django import forms
from apps.cars.models import CarBrand, CarCategory


class CarFilterForm(forms.Form):
    """Filter cars by brand, category, price range, year."""
    brand = forms.ModelChoiceField(
        queryset=CarBrand.objects.all().order_by('name'),
        required=False,
        empty_label='All brands',
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    category = forms.ModelChoiceField(
        queryset=CarCategory.objects.all().order_by('name'),
        required=False,
        empty_label='All categories',
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    min_price = forms.IntegerField(required=False, min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Min price'}))
    max_price = forms.IntegerField(required=False, min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Max price'}))
    search = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Search...'}))
