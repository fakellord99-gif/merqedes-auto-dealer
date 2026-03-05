"""Documents API serializers."""
from rest_framework import serializers
from apps.documents.models import Document
from apps.documents.validators import validate_upload_file


class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = (
            'id', 'doc_type', 'file', 'original_filename', 'mime_type',
            'file_size', 'description', 'created_at',
        )
        read_only_fields = ('original_filename', 'mime_type', 'file_size', 'created_at')

    def validate_file(self, value):
        if not value:
            raise serializers.ValidationError('No file provided.')
        try:
            validate_upload_file(value)
        except ValueError as e:
            raise serializers.ValidationError(str(e))
        return value
