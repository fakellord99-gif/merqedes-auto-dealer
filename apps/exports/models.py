"""
Exports app - ExportHistory.
"""
from django.db import models
from django.conf import settings


class ExportHistory(models.Model):
    """Record of export (Excel/Word/PDF) for auditing."""
    class Format(models.TextChoices):
        EXCEL = 'excel', 'Excel'
        WORD = 'word', 'Word'
        PDF = 'pdf', 'PDF'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='export_history',
        db_index=True
    )
    export_format = models.CharField(max_length=10, choices=Format.choices, db_index=True)
    export_type = models.CharField(max_length=100, db_index=True)  # e.g. 'car_list', 'sales_report'
    file_name = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'exports_exporthistory'
        verbose_name = 'Export History'
        verbose_name_plural = 'Export Histories'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.export_type} as {self.export_format} at {self.created_at}"
