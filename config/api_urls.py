"""
REST API URL configuration - routers and auth.
At least 20 endpoints for Merqedes Dealer API.
"""
from django.urls import path, include
from rest_framework import renderers, parsers
from rest_framework.routers import DefaultRouter, APIRootView as DRFAPIRootView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

from apps.accounts.api_views import RegisterAPIView, ProfileAPIView, JWTLoginView
from apps.cars.api_views import CarBrandViewSet, CarCategoryViewSet, CarViewSet, FavoriteCarViewSet
from apps.bookings.api_views import TestDriveBookingViewSet
from apps.orders.api_views import OrderViewSet
from apps.documents.api_views import DocumentViewSet
from apps.reviews.api_views import ReviewViewSet, CarReviewViewSet
from apps.notifications.api_views import NotificationViewSet
from apps.exports.api_views import ExportAPIView


class APIRootView(DRFAPIRootView):
    """API root with explicit renderer/parser classes so OPTIONS returns valid metadata (renders/parses)."""
    renderer_classes = [renderers.JSONRenderer, renderers.BrowsableAPIRenderer]
    parser_classes = [parsers.JSONParser, parsers.FormParser, parsers.MultiPartParser]


router = DefaultRouter()
router.APIRootView = APIRootView
router.register(r'cars', CarViewSet, basename='car')
router.register(r'brands', CarBrandViewSet, basename='brand')
router.register(r'categories', CarCategoryViewSet, basename='category')
router.register(r'favorites', FavoriteCarViewSet, basename='favorite')
router.register(r'test-drive', TestDriveBookingViewSet, basename='testdrive')
router.register(r'orders', OrderViewSet, basename='order')
router.register(r'documents', DocumentViewSet, basename='document')
router.register(r'reviews', ReviewViewSet, basename='review')
router.register(r'notifications', NotificationViewSet, basename='notification')

urlpatterns = [
    path('auth/register/', RegisterAPIView.as_view(), name='api_register'),
    path('auth/login/', JWTLoginView.as_view(), name='token_obtain_pair'),
    path('me/', ProfileAPIView.as_view()),
    path('export/', ExportAPIView.as_view()),
    path('', include(router.urls)),
    # Nested: car reviews
    path('cars/<int:car_id>/reviews/', CarReviewViewSet.as_view({'get': 'list'}), name='car-reviews'),
    # Schema & Swagger
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    path('docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]
