"""
Cars app - CarBrand, CarModel, CarCategory, Car, CarImage, CarSpecification, FavoriteCars.
"""
from django.db import models
from django.conf import settings


class CarCategory(models.Model):
    """Category of car: Sedan, SUV, etc."""
    name = models.CharField(max_length=100, unique=True, db_index=True)
    slug = models.SlugField(unique=True, max_length=100)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'cars_carcategory'
        verbose_name = 'Car Category'
        verbose_name_plural = 'Car Categories'

    def __str__(self):
        return self.name


class CarBrand(models.Model):
    """Car manufacturer brand."""
    name = models.CharField(max_length=100, unique=True, db_index=True)
    country = models.CharField(max_length=100, blank=True)
    logo = models.ImageField(upload_to='brands/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'cars_carbrand'
        verbose_name = 'Car Brand'
        verbose_name_plural = 'Car Brands'
        ordering = ['name']

    def __str__(self):
        return self.name


class CarModel(models.Model):
    """Model of car under a brand (e.g. E-Class, C-Class)."""
    brand = models.ForeignKey(
        CarBrand,
        on_delete=models.CASCADE,
        related_name='models',
        db_index=True
    )
    name = models.CharField(max_length=100, db_index=True)
    category = models.ForeignKey(
        CarCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='car_models',
        db_index=True
    )

    class Meta:
        db_table = 'cars_carmodel'
        verbose_name = 'Car Model'
        verbose_name_plural = 'Car Models'
        unique_together = [['brand', 'name']]
        ordering = ['brand', 'name']

    def __str__(self):
        return f"{self.brand.name} {self.name}"


class Car(models.Model):
    """
    Single vehicle instance (inventory item).
    """
    class Status(models.TextChoices):
        AVAILABLE = 'available', 'Available'
        RESERVED = 'reserved', 'Reserved'
        SOLD = 'sold', 'Sold'
        MAINTENANCE = 'maintenance', 'Maintenance'

    car_model = models.ForeignKey(
        CarModel,
        on_delete=models.CASCADE,
        related_name='cars',
        db_index=True
    )
    vin = models.CharField(max_length=17, unique=True, db_index=True)
    year = models.PositiveIntegerField(db_index=True)
    price = models.DecimalField(max_digits=12, decimal_places=2, db_index=True)
    mileage = models.PositiveIntegerField(default=0)  # km
    color = models.CharField(max_length=50, blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.AVAILABLE,
        db_index=True
    )
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'cars_car'
        verbose_name = 'Car'
        verbose_name_plural = 'Cars'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status', 'price']),
            models.Index(fields=['year', 'car_model']),
        ]

    def __str__(self):
        return f"{self.car_model} ({self.vin})"


class CarImage(models.Model):
    """Image for a car."""
    car = models.ForeignKey(
        Car,
        on_delete=models.CASCADE,
        related_name='images',
        db_index=True
    )
    image = models.ImageField(upload_to='cars/')
    caption = models.CharField(max_length=200, blank=True)
    is_primary = models.BooleanField(default=False)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        db_table = 'cars_carimage'
        verbose_name = 'Car Image'
        verbose_name_plural = 'Car Images'
        ordering = ['order', 'id']

    def __str__(self):
        return f"Image for {self.car}"


class CarSpecification(models.Model):
    """Key-value specification for a car (engine, fuel, etc.)."""
    car = models.ForeignKey(
        Car,
        on_delete=models.CASCADE,
        related_name='specifications',
        db_index=True
    )
    name = models.CharField(max_length=100, db_index=True)
    value = models.CharField(max_length=255)

    class Meta:
        db_table = 'cars_carspecification'
        verbose_name = 'Car Specification'
        verbose_name_plural = 'Car Specifications'
        unique_together = [['car', 'name']]

    def __str__(self):
        return f"{self.name}: {self.value}"


class FavoriteCar(models.Model):
    """User's favorite cars (M2M through model for extra fields if needed)."""
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='favorite_cars',
        db_index=True
    )
    car = models.ForeignKey(
        Car,
        on_delete=models.CASCADE,
        related_name='favorited_by',
        db_index=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'cars_favoritecar'
        verbose_name = 'Favorite Car'
        verbose_name_plural = 'Favorite Cars'
        unique_together = [['user', 'car']]

    def __str__(self):
        return f"{self.user} likes {self.car}"
