"""Web (template) URL routes."""
from django.urls import path
from django.views.generic import TemplateView

from apps.accounts.views import LoginView, logout_view, RegisterView
from apps.cars.views import CarListView, CarDetailView
from apps.bookings.views import TestDriveBookingCreateView, MyBookingsListView
from apps.orders.views import MyOrdersListView, OrderDetailView
from apps.documents.views import DocumentUploadView, MyDocumentsListView
from apps.exports.views import ExportReportView

urlpatterns = [
    path('', CarListView.as_view(), name='home'),
    path('cars/', CarListView.as_view(), name='car_list'),
    path('cars/<int:pk>/', CarDetailView.as_view(), name='car_detail'),
    path('cars/<int:car_id>/book-test-drive/', TestDriveBookingCreateView.as_view(), name='book_test_drive'),
    path('accounts/login/', LoginView.as_view(), name='login'),
    path('accounts/logout/', logout_view, name='logout'),
    path('accounts/register/', RegisterView.as_view(), name='register'),
    path('dashboard/', TemplateView.as_view(template_name='dashboard.html'), name='dashboard'),
    path('bookings/', MyBookingsListView.as_view(), name='my_bookings'),
    path('orders/', MyOrdersListView.as_view(), name='my_orders'),
    path('orders/<int:pk>/', OrderDetailView.as_view(), name='order_detail'),
    path('documents/upload/', DocumentUploadView.as_view(), name='upload_document'),
    path('documents/', MyDocumentsListView.as_view(), name='my_documents'),
    path('export/', ExportReportView.as_view(), name='export_report'),
]
