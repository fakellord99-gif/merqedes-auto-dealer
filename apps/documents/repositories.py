"""Documents repository - Document file access."""


class DocumentRepository:
    @staticmethod
    def get_user_documents(user):
        from apps.documents.models import Document
        return Document.objects.filter(user=user).order_by('-created_at')

    @staticmethod
    def create(user, file, doc_type, original_filename='', mime_type='', file_size=0, description=''):
        from apps.documents.models import Document
        return Document.objects.create(
            user=user,
            file=file,
            doc_type=doc_type,
            original_filename=original_filename or file.name,
            mime_type=mime_type,
            file_size=file_size,
            description=description,
        )
