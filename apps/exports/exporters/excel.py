"""
Excel export via openpyxl.
"""
from django.http import HttpResponse


class ExcelExporter:
    """Generate .xlsx files using openpyxl."""

    CONTENT_TYPE = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    EXTENSION = 'xlsx'

    @classmethod
    def export_cars(cls, queryset, filename='merqedes_cars.xlsx'):
        try:
            import openpyxl
            from openpyxl.styles import Font, Alignment
        except ImportError:
            raise ValueError('openpyxl is required for Excel export. pip install openpyxl')
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = 'Cars'
        headers = ['VIN', 'Brand', 'Model', 'Year', 'Price', 'Mileage', 'Color', 'Status']
        for col, h in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col, value=h)
            cell.font = Font(bold=True)
            cell.alignment = Alignment(horizontal='center')
        for row, car in enumerate(queryset, 2):
            ws.cell(row=row, column=1, value=car.vin)
            ws.cell(row=row, column=2, value=car.car_model.brand.name if car.car_model else '')
            ws.cell(row=row, column=3, value=car.car_model.name if car.car_model else '')
            ws.cell(row=row, column=4, value=car.year)
            ws.cell(row=row, column=5, value=float(car.price))
            ws.cell(row=row, column=6, value=car.mileage)
            ws.cell(row=row, column=7, value=car.color)
            ws.cell(row=row, column=8, value=car.status)
        response = HttpResponse(content_type=cls.CONTENT_TYPE)
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        wb.save(response)
        return response

    @classmethod
    def export_orders(cls, queryset, filename='merqedes_orders.xlsx'):
        try:
            import openpyxl
            from openpyxl.styles import Font
        except ImportError:
            raise ValueError('openpyxl is required for Excel export.')
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = 'My Orders'
        headers = ['Order ID', 'Car', 'Total', 'Status', 'Date']
        for col, h in enumerate(headers, 1):
            ws.cell(row=1, column=col, value=h).font = Font(bold=True)
        for row, order in enumerate(queryset, 2):
            ws.cell(row=row, column=1, value=order.id)
            ws.cell(row=row, column=2, value=str(order.car))
            ws.cell(row=row, column=3, value=float(order.total_amount))
            ws.cell(row=row, column=4, value=order.status)
            ws.cell(row=row, column=5, value=order.created_at.strftime('%Y-%m-%d') if order.created_at else '')
        response = HttpResponse(content_type=cls.CONTENT_TYPE)
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        wb.save(response)
        return response
