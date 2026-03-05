"""
Export service - Excel, Word, PDF generation.
Delegates to exporters (openpyxl, python-docx, reportlab).
"""
from apps.cars.models import Car
from apps.orders.models import Order
from apps.exports.exporters import ExcelExporter, WordExporter, PDFExporter


# Format -> exporter class and filename prefix
_EXPORTERS = {
    'excel': (ExcelExporter, 'merqedes'),
    'word': (WordExporter, 'merqedes'),
    'pdf': (PDFExporter, 'merqedes'),
}


class ExportService:
    """Generate export files for cars, orders. Uses Excel/Word/PDF exporters."""

    @staticmethod
    def export(user, export_format, export_type, request=None):
        if export_format not in _EXPORTERS:
            raise ValueError(f'Unsupported format: {export_format}. Use excel, word, or pdf.')
        exporter_cls, prefix = _EXPORTERS[export_format]
        ext = exporter_cls.EXTENSION

        if export_type == 'cars':
            queryset = Car.objects.select_related('car_model__brand', 'car_model__category').filter(
                status=Car.Status.AVAILABLE
            )[:500]
            filename = f'{prefix}_cars.{ext}'
            return exporter_cls.export_cars(queryset, filename=filename)
        if export_type == 'orders' and user:
            queryset = Order.objects.select_related('car__car_model__brand').filter(user=user)[:500]
            filename = f'{prefix}_orders.{ext}'
            return exporter_cls.export_orders(queryset, filename=filename)
        raise ValueError(f'Unsupported export_type: {export_type}')
