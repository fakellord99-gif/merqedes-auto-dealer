"""Orders API."""
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.orders.models import Order
from apps.orders.serializers import OrderSerializer, OrderCreateSerializer
from apps.orders.repositories import OrderRepository
from apps.core.services import ActivityLogService


class OrderViewSet(viewsets.ModelViewSet):
    """
    GET /api/orders/ - my orders.
    POST /api/orders/ - create order.
    GET /api/orders/{id}/ - order detail.
    """
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return OrderRepository.get_user_orders(self.request.user)

    def get_serializer_class(self):
        if self.action == 'create':
            return OrderCreateSerializer
        return OrderSerializer

    def get_object(self):
        return OrderRepository.get_by_id(self.kwargs['pk'], self.request.user)

    def perform_create(self, serializer):
        order = serializer.save(user=self.request.user)
        ActivityLogService.log(
            self.request.user, 'order',
            'Order', order.id,
            message=f'Order created for car {order.car_id}',
            request=self.request,
        )
