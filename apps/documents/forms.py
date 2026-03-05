"""Document upload form with file validation."""
from django import forms
from apps.documents.models import Document
from apps.documents.validators import (
    validate_upload_file,
    ALLOWED_EXTENSIONS,
)


class DocumentUploadForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ('doc_type', 'file', 'description')
        widgets = {
            'doc_type': forms.Select(attrs={'class': 'form-select'}),
            'file': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': ','.join(ALLOWED_EXTENSIONS),
            }),
            'description': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Optional description'}),
        }

    def clean_file(self):
        file_obj = self.cleaned_data.get('file')
        if not file_obj:
            raise forms.ValidationError('Please select a file.')
        try:
            validate_upload_file(file_obj)
        except ValueError as e:
            raise forms.ValidationError(str(e))
        return file_obj
