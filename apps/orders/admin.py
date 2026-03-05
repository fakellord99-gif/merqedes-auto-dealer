from django.contrib import admin
from .models import Order, Payment


class PaymentInline(admin.TabularInline):
    model = Payment
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'car', 'total_amount', 'status', 'created_at')
    list_filter = ('status',)
    raw_id_fields = ('user', 'car')
    inlines = (PaymentInline,)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'amount', 'method', 'status', 'created_at')
    list_filter = ('status', 'method')
    raw_id_fields = ('order',)
