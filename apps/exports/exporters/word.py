"""
Word export via python-docx.
"""
from django.http import HttpResponse


class WordExporter:
    """Generate .docx files using python-docx."""

    CONTENT_TYPE = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
    EXTENSION = 'docx'

    @classmethod
    def export_cars(cls, queryset, filename='merqedes_cars.docx'):
        try:
            from docx import Document
        except ImportError:
            raise ValueError('python-docx is required. pip install python-docx')
        doc = Document()
        doc.add_heading('Merqedes Dealer - Car List', 0)
        table = doc.add_table(rows=1, cols=8)
        table.style = 'Table Grid'
        hdr = table.rows[0].cells
        for i, text in enumerate(['VIN', 'Brand', 'Model', 'Year', 'Price', 'Mileage', 'Color', 'Status']):
            hdr[i].text = text
        for car in queryset:
            row = table.add_row().cells
            row[0].text = car.vin
            row[1].text = car.car_model.brand.name if car.car_model else ''
            row[2].text = car.car_model.name if car.car_model else ''
            row[3].text = str(car.year)
            row[4].text = str(car.price)
            row[5].text = str(car.mileage)
            row[6].text = car.color or ''
            row[7].text = car.status
        response = HttpResponse(content_type=cls.CONTENT_TYPE)
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        doc.save(response)
        return response

    @classmethod
    def export_orders(cls, queryset, filename='merqedes_orders.docx'):
        try:
            from docx import Document
        except ImportError:
            raise ValueError('python-docx is required.')
        doc = Document()
        doc.add_heading('My Orders', 0)
        table = doc.add_table(rows=1, cols=5)
        table.style = 'Table Grid'
        for i, text in enumerate(['Order ID', 'Car', 'Total', 'Status', 'Date']):
            table.rows[0].cells[i].text = text
        for order in queryset:
            row = table.add_row().cells
            row[0].text = str(order.id)
            row[1].text = str(order.car)
            row[2].text = str(order.total_amount)
            row[3].text = order.status
            row[4].text = order.created_at.strftime('%Y-%m-%d') if order.created_at else ''
        response = HttpResponse(content_type=cls.CONTENT_TYPE)
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        doc.save(response)
        return response
