"""
Cars API serializers.
"""
from rest_framework import serializers
from apps.cars.models import CarBrand, CarCategory, CarModel, Car, CarImage, CarSpecification, FavoriteCar


class CarBrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarBrand
        fields = ('id', 'name', 'country', 'logo')


class CarCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = CarCategory
        fields = ('id', 'name', 'slug', 'description')


class CarModelListSerializer(serializers.ModelSerializer):
    brand = CarBrandSerializer(read_only=True)
    category = CarCategorySerializer(read_only=True)

    class Meta:
        model = CarModel
        fields = ('id', 'name', 'brand', 'category')


class CarImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarImage
        fields = ('id', 'image', 'caption', 'is_primary', 'order')


class CarSpecificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarSpecification
        fields = ('name', 'value')


class CarListSerializer(serializers.ModelSerializer):
    car_model = CarModelListSerializer(read_only=True)
    primary_image = serializers.SerializerMethodField()

    class Meta:
        model = Car
        fields = ('id', 'vin', 'year', 'price', 'mileage', 'color', 'status', 'car_model', 'primary_image')

    def get_primary_image(self, obj):
        img = obj.images.filter(is_primary=True).first() or obj.images.first()
        if img:
            request = self.context.get('request')
            return request.build_absolute_uri(img.image.url) if request else img.image.url
        return None


class CarDetailSerializer(serializers.ModelSerializer):
    car_model = CarModelListSerializer(read_only=True)
    images = CarImageSerializer(many=True, read_only=True)
    specifications = CarSpecificationSerializer(many=True, read_only=True)
    is_favorite = serializers.SerializerMethodField()

    class Meta:
        model = Car
        fields = (
            'id', 'vin', 'year', 'price', 'mileage', 'color', 'status',
            'description', 'car_model', 'images', 'specifications', 'is_favorite',
            'created_at', 'updated_at',
        )

    def get_is_favorite(self, obj):
        user = self.context.get('request').user if self.context.get('request') else None
        if user and user.is_authenticated:
            return obj.favorited_by.filter(user=user).exists()
        return False


class FavoriteCarSerializer(serializers.ModelSerializer):
    car = CarListSerializer(read_only=True)

    class Meta:
        model = FavoriteCar
        fields = ('id', 'car', 'created_at')
