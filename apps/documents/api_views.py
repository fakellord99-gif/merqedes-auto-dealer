"""Documents API - file upload."""
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response

from apps.documents.serializers import DocumentSerializer
from apps.documents.repositories import DocumentRepository
from apps.documents.services import DocumentUploadService
from apps.core.services import ActivityLogService


class DocumentViewSet(viewsets.ModelViewSet):
    """
    GET /api/documents/ - my documents.
    POST /api/documents/ - upload document.
    GET /api/documents/{id}/ - document detail.
    DELETE /api/documents/{id}/ - delete document.
    """
    serializer_class = DocumentSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser)

    def get_queryset(self):
        return DocumentRepository.get_user_documents(self.request.user)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        file_obj = data.get('file')
        doc_type = data.get('doc_type', 'other')
        description = data.get('description', '')
        try:
            doc = DocumentUploadService.upload(
                user=request.user,
                file_obj=file_obj,
                doc_type=doc_type,
                description=description,
                request=request,
            )
            ActivityLogService.log(
                request.user, 'upload',
                'Document', doc.id,
                message=f'Uploaded {doc.original_filename}',
                request=request,
            )
        except ValueError as e:
            raise ValidationError(str(e))
        return Response(DocumentSerializer(doc).data, status=status.HTTP_201_CREATED)
