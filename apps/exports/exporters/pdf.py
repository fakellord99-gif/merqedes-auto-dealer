"""
PDF export via reportlab.
"""
from django.http import HttpResponse


class PDFExporter:
    """Generate .pdf files using reportlab."""

    CONTENT_TYPE = 'application/pdf'
    EXTENSION = 'pdf'

    @classmethod
    def export_cars(cls, queryset, filename='merqedes_cars.pdf'):
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
            from reportlab.lib import colors
        except ImportError:
            raise ValueError('reportlab is required. pip install reportlab')
        response = HttpResponse(content_type=cls.CONTENT_TYPE)
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        doc = SimpleDocTemplate(response, pagesize=A4)
        data = [['VIN', 'Brand', 'Model', 'Year', 'Price', 'Mileage', 'Color', 'Status']]
        for car in queryset:
            data.append([
                car.vin,
                car.car_model.brand.name if car.car_model else '',
                car.car_model.name if car.car_model else '',
                str(car.year),
                str(car.price),
                str(car.mileage),
                car.color or '',
                car.status,
            ])
        t = Table(data)
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ]))
        doc.build([t])
        return response

    @classmethod
    def export_orders(cls, queryset, filename='merqedes_orders.pdf'):
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
            from reportlab.lib import colors
        except ImportError:
            raise ValueError('reportlab is required.')
        response = HttpResponse(content_type=cls.CONTENT_TYPE)
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        doc = SimpleDocTemplate(response, pagesize=A4)
        data = [['Order ID', 'Car', 'Total', 'Status', 'Date']]
        for order in queryset:
            data.append([
                str(order.id),
                str(order.car)[:40],
                str(order.total_amount),
                order.status,
                order.created_at.strftime('%Y-%m-%d') if order.created_at else '',
            ])
        t = Table(data)
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ]))
        doc.build([t])
        return response
