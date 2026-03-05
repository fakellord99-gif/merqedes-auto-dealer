"""Export views - select format and trigger export."""
from django.shortcuts import render, redirect
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages

from apps.accounts.permissions import PermissionRequiredMixin
from apps.exports.services import ExportService
from apps.exports.models import ExportHistory
from apps.core.services import ActivityLogService


class ExportReportView(PermissionRequiredMixin, LoginRequiredMixin, TemplateView):
    """Page to select export format and type, then download. Requires export permission (Manager/Admin)."""
    template_name = 'exports/export_report.html'
    permission_required = ['exports.add_exporthistory', 'exports.view_exporthistory']

    def post(self, request, *args, **kwargs):
        export_format = request.POST.get('format', 'excel').lower()
        export_type = request.POST.get('export_type', 'cars')
        if export_format not in ('excel', 'word', 'pdf'):
            messages.error(request, 'Invalid format.')
            return redirect('export_report')
        try:
            response = ExportService.export(
                user=request.user,
                export_format=export_format,
                export_type=export_type,
                request=request,
            )
            ExportHistory.objects.create(
                user=request.user,
                export_format=export_format,
                export_type=export_type,
            )
            ActivityLogService.log(
                request.user, 'export', 'ExportHistory', None,
                message=f'Exported {export_type} as {export_format}',
                request=request,
            )
            return response
        except ValueError as e:
            messages.error(request, str(e))
            return redirect('export_report')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['formats'] = [('excel', 'Excel'), ('word', 'Word'), ('pdf', 'PDF')]
        ctx['export_types'] = [('cars', 'Car list'), ('orders', 'My orders')]
        return ctx
