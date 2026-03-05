"""
Document upload service - validation, MIME type detection, persistence.
"""
import os
from apps.documents.validators import (
    validate_upload_file,
    validate_mime_type,
    validate_filename,
)
from apps.documents.validators import EXTENSION_MIME_MAP


class DocumentUploadService:
    """Validate and save uploaded documents."""

    @staticmethod
    def get_mime_type(file_obj):
        """Try to detect MIME type from content (magic) or from extension."""
        try:
            import magic
            file_obj.seek(0)
            mime = magic.from_buffer(file_obj.read(2048), mime=True)
            file_obj.seek(0)
            return mime or 'application/octet-stream'
        except Exception:
            if hasattr(file_obj, 'seek'):
                file_obj.seek(0)
        ext = os.path.splitext(getattr(file_obj, 'name', ''))[1].lower()
        return EXTENSION_MIME_MAP.get(ext, 'application/octet-stream')

    @staticmethod
    def upload(user, file_obj, doc_type='other', description='', request=None):
        validate_upload_file(file_obj)
        mime_type = DocumentUploadService.get_mime_type(file_obj)
        validate_mime_type(mime_type)
        original_filename = validate_filename(getattr(file_obj, 'name', '') or 'document')
        from apps.documents.repositories import DocumentRepository
        doc = DocumentRepository.create(
            user=user,
            file=file_obj,
            doc_type=doc_type,
            original_filename=original_filename,
            mime_type=mime_type,
            file_size=file_obj.size,
            description=description,
        )
        return doc
