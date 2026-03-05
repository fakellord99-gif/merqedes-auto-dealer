"""
File upload validation - extensions, MIME types, size, filename safety.
"""
import os
import re
from django.conf import settings

# Allowed file extensions (lowercase)
ALLOWED_EXTENSIONS = frozenset({'.pdf', '.jpg', '.jpeg', '.png', '.gif'})

# Allowed MIME types (server-side check; extension is validated first)
ALLOWED_MIME_TYPES = frozenset({
    'application/pdf',
    'image/jpeg',
    'image/png',
    'image/gif',
})

# Extension -> MIME mapping for validation
EXTENSION_MIME_MAP = {
    '.pdf': 'application/pdf',
    '.jpg': 'image/jpeg',
    '.jpeg': 'image/jpeg',
    '.png': 'image/png',
    '.gif': 'image/gif',
}

# Max file size in bytes (default 10 MB)
def get_max_file_size():
    return getattr(settings, 'FILE_UPLOAD_MAX_MEMORY_SIZE', 10 * 1024 * 1024)

# Filename: allow alphanumeric, spaces, dots, hyphens, underscores. Reject path parts.
SAFE_FILENAME_PATTERN = re.compile(r'^[a-zA-Z0-9_\-. ]+$')
MAX_FILENAME_LENGTH = 255


class FileValidationError(ValueError):
    """Raised when file validation fails."""
    pass


def validate_file_extension(filename: str) -> None:
    """Raise FileValidationError if extension is not allowed."""
    if not filename or not filename.strip():
        raise FileValidationError('Filename is required.')
    base, ext = os.path.splitext(filename)
    ext = ext.lower()
    if ext not in ALLOWED_EXTENSIONS:
        allowed = ', '.join(sorted(ALLOWED_EXTENSIONS))
        raise FileValidationError(f'File type not allowed. Allowed: {allowed}')


def validate_file_size(size: int) -> None:
    """Raise FileValidationError if size exceeds limit."""
    max_size = get_max_file_size()
    if size <= 0:
        raise FileValidationError('File is empty.')
    if size > max_size:
        max_mb = max_size // (1024 * 1024)
        raise FileValidationError(f'File too large. Maximum size is {max_mb} MB.')


def validate_filename(filename: str) -> str:
    """
    Validate and sanitize filename. Returns safe basename.
    Rejects path traversal and dangerous characters.
    """
    if not filename or not isinstance(filename, str):
        raise FileValidationError('Filename is required.')
    # Use only the base name (no path)
    name = os.path.basename(filename).strip()
    if not name:
        raise FileValidationError('Invalid filename.')
    if len(name) > MAX_FILENAME_LENGTH:
        raise FileValidationError(f'Filename too long (max {MAX_FILENAME_LENGTH} characters).')
    if '..' in filename or '/' in filename or '\\' in filename:
        raise FileValidationError('Invalid filename: path components not allowed.')
    if not SAFE_FILENAME_PATTERN.match(name):
        raise FileValidationError('Filename contains invalid characters.')
    return name


def validate_mime_type(mime_type: str) -> None:
    """Raise FileValidationError if MIME type is not allowed."""
    if not mime_type:
        raise FileValidationError('Could not determine file type.')
    if mime_type.lower() not in ALLOWED_MIME_TYPES:
        raise FileValidationError(f'File type not allowed: {mime_type}')


def validate_upload_file(file_obj) -> None:
    """
    Run all validations on an uploaded file object (e.g. request.FILES['file']).
    Raises FileValidationError on failure.
    """
    if not file_obj:
        raise FileValidationError('No file provided.')
    name = getattr(file_obj, 'name', None) or 'document'
    size = getattr(file_obj, 'size', 0)
    validate_filename(name)
    validate_file_extension(name)
    validate_file_size(size)
