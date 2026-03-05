from django.contrib import admin
from .models import ExportHistory


@admin.register(ExportHistory)
class ExportHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'export_format', 'export_type', 'created_at')
    list_filter = ('export_format', 'export_type')
    raw_id_fields = ('user',)
