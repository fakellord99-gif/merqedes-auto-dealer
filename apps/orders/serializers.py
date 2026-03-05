"""Orders API serializers."""
from rest_framework import serializers
from apps.orders.models import Order, Payment
from apps.cars.serializers import CarListSerializer


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ('id', 'amount', 'method', 'status', 'transaction_id', 'paid_at', 'created_at')
        read_only_fields = ('id', 'created_at')


class OrderSerializer(serializers.ModelSerializer):
    car = CarListSerializer(read_only=True)
    payments = PaymentSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = (
            'id', 'car', 'total_amount', 'status', 'delivery_address',
            'notes', 'payments', 'created_at', 'updated_at',
        )
        read_only_fields = ('status', 'created_at', 'updated_at')


class OrderCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ('car', 'total_amount', 'delivery_address', 'notes')

    def validate_car(self, value):
        if value.status != 'available':
            raise serializers.ValidationError('This car is not available for purchase.')
        return value
