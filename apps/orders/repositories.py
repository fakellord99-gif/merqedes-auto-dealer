"""Orders repository - Order and Payment data access."""


class OrderRepository:
    @staticmethod
    def get_user_orders(user):
        from apps.orders.models import Order
        return Order.objects.select_related('car__car_model__brand').prefetch_related(
            'payments'
        ).filter(user=user).order_by('-created_at')

    @staticmethod
    def get_by_id(order_id, user=None):
        from apps.orders.models import Order
        qs = Order.objects.select_related('car__car_model__brand').prefetch_related('payments')
        if user and not user.is_superuser:
            qs = qs.filter(user=user)
        return qs.filter(pk=order_id).first()

    @staticmethod
    def create(user, car, total_amount, delivery_address='', notes=''):
        from apps.orders.models import Order
        return Order.objects.create(
            user=user,
            car=car,
            total_amount=total_amount,
            delivery_address=delivery_address,
            notes=notes,
        )
