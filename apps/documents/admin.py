from django.contrib import admin
from .models import Document


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'doc_type', 'original_filename', 'file_size', 'created_at')
    list_filter = ('doc_type',)
    raw_id_fields = ('user',)
