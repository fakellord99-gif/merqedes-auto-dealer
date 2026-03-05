"""
Export API - generate Excel/Word/PDF.
"""
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from apps.accounts.permissions import HasAnyPermission
from apps.exports.services import ExportService
from apps.exports.models import ExportHistory
from apps.core.services import ActivityLogService


class ExportAPIView(APIView):
    """
    POST /api/export/ - body: { "format": "excel|word|pdf", "export_type": "cars|orders|report" }
    Returns file download or URL. Requires exports.add_exporthistory (Manager/Admin).
    """
    permission_classes = [IsAuthenticated, HasAnyPermission]
    permissions_required = ['exports.add_exporthistory', 'exports.view_exporthistory']

    def post(self, request):
        export_format = request.data.get('format', 'excel').lower()
        export_type = request.data.get('export_type', 'cars')
        if export_format not in ('excel', 'word', 'pdf'):
            return Response(
                {'error': 'Invalid format. Use excel, word, or pdf.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            file_response = ExportService.export(
                user=request.user,
                export_format=export_format,
                export_type=export_type,
                request=request,
            )
            ExportHistory.objects.create(
                user=request.user,
                export_format=export_format,
                export_type=export_type,
                file_name=getattr(file_response, 'filename', ''),
            )
            ActivityLogService.log(
                request.user, 'export',
                'ExportHistory', None,
                message=f'Exported {export_type} as {export_format}',
                request=request,
            )
            return file_response
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
