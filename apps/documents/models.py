"""
Documents app - Document (file uploads).
"""
from django.db import models
from django.conf import settings


class DocumentType(models.TextChoices):
    DRIVER_LICENSE = 'driver_license', 'Driver License'
    PURCHASE_DOCUMENT = 'purchase_document', 'Purchase Document'
    OTHER = 'other', 'Other'


class Document(models.Model):
    """Uploaded document (driver license, purchase docs, etc.)."""
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='documents',
        db_index=True
    )
    doc_type = models.CharField(
        max_length=30,
        choices=DocumentType.choices,
        default=DocumentType.OTHER,
        db_index=True
    )
    file = models.FileField(upload_to='documents/%Y/%m/')
    original_filename = models.CharField(max_length=255, blank=True)
    mime_type = models.CharField(max_length=100, blank=True)
    file_size = models.PositiveIntegerField(default=0)  # bytes
    description = models.CharField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'documents_document'
        verbose_name = 'Document'
        verbose_name_plural = 'Documents'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'doc_type']),
        ]

    def __str__(self):
        return f"{self.get_doc_type_display()} - {self.original_filename or self.file.name}"
