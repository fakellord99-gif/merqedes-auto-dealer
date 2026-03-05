from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'car', 'rating', 'is_approved', 'created_at')
    list_filter = ('rating', 'is_approved')
    raw_id_fields = ('user', 'car')
