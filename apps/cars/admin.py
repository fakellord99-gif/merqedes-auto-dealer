from django.contrib import admin
from .models import CarBrand, CarCategory, CarModel, Car, CarImage, CarSpecification, FavoriteCar


@admin.register(CarBrand)
class CarBrandAdmin(admin.ModelAdmin):
    list_display = ('name', 'country')


@admin.register(CarCategory)
class CarCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')


@admin.register(CarModel)
class CarModelAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'category')
    list_filter = ('brand', 'category')


class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 0


class CarSpecificationInline(admin.TabularInline):
    model = CarSpecification
    extra = 0


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('vin', 'car_model', 'year', 'price', 'status', 'created_at')
    list_filter = ('status', 'car_model__brand')
    search_fields = ('vin', 'car_model__name')
    inlines = (CarImageInline, CarSpecificationInline)


@admin.register(FavoriteCar)
class FavoriteCarAdmin(admin.ModelAdmin):
    list_display = ('user', 'car', 'created_at')
    raw_id_fields = ('user', 'car')
