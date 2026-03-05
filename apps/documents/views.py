"""Documents views - upload and list."""
from django.shortcuts import render, redirect
from django.views.generic import CreateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.urls import reverse_lazy

from apps.documents.models import Document
from apps.documents.forms import DocumentUploadForm
from apps.documents.services import DocumentUploadService
from apps.core.services import ActivityLogService


class DocumentUploadView(LoginRequiredMixin, CreateView):
    """Upload a document."""
    model = Document
    form_class = DocumentUploadForm
    template_name = 'documents/upload.html'
    success_url = reverse_lazy('my_documents')

    def form_valid(self, form):
        file_obj = self.request.FILES.get('file')
        if not file_obj:
            form.add_error('file', 'Please select a file.')
            return self.form_invalid(form)
        try:
            doc = DocumentUploadService.upload(
                user=self.request.user,
                file_obj=file_obj,
                doc_type=form.cleaned_data.get('doc_type', 'other'),
                description=form.cleaned_data.get('description', ''),
                request=self.request,
            )
            ActivityLogService.log(
                self.request.user, 'upload', 'Document', doc.id,
                message=f'Uploaded {doc.original_filename}',
                request=self.request,
            )
            messages.success(self.request, 'Document uploaded.')
            return redirect(self.success_url)
        except ValueError as e:
            form.add_error('file', str(e))
            return self.form_invalid(form)


class MyDocumentsListView(LoginRequiredMixin, ListView):
    """User's documents."""
    model = Document
    template_name = 'documents/my_documents.html'
    context_object_name = 'documents'

    def get_queryset(self):
        return Document.objects.filter(user=self.request.user).order_by('-created_at')
