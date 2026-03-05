"""Reviews API serializers."""
from rest_framework import serializers
from apps.reviews.models import Review
from apps.accounts.serializers import UserSerializer


class ReviewSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Review
        fields = ('id', 'user', 'car', 'rating', 'title', 'text', 'is_approved', 'created_at', 'updated_at')
        read_only_fields = ('user', 'is_approved', 'created_at', 'updated_at')


class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ('car', 'rating', 'title', 'text')

    def validate_rating(self, value):
        if not 1 <= value <= 5:
            raise serializers.ValidationError('Rating must be between 1 and 5.')
        return value
