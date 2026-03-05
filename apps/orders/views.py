"""Orders views - my orders."""
from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin

from apps.orders.models import Order
from apps.orders.repositories import OrderRepository


class MyOrdersListView(LoginRequiredMixin, ListView):
    """User's orders."""
    template_name = 'orders/my_orders.html'
    context_object_name = 'orders'

    def get_queryset(self):
        return OrderRepository.get_user_orders(self.request.user)


class OrderDetailView(LoginRequiredMixin, DetailView):
    """Order detail."""
    model = Order
    template_name = 'orders/order_detail.html'
    context_object_name = 'order'

    def get_queryset(self):
        return OrderRepository.get_user_orders(self.request.user)
