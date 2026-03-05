from django.contrib import admin
from .models import ActivityLog


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'action', 'model_name', 'created_at')
    list_filter = ('action', 'created_at')
    search_fields = ('user__email', 'message')
    readonly_fields = ('user', 'action', 'model_name', 'object_id', 'message', 'ip_address', 'user_agent', 'created_at')
    date_hierarchy = 'created_at'
