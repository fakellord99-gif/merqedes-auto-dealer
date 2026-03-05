"""Notifications API."""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.notifications.models import Notification
from apps.notifications.serializers import NotificationSerializer
from apps.notifications.repositories import NotificationRepository


class NotificationViewSet(viewsets.ReadOnlyModelViewSet):
    """
    GET /api/notifications/ - my notifications.
    GET /api/notifications/unread/ - unread only.
    POST /api/notifications/{id}/read/ - mark as read.
    """
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        unread = self.request.query_params.get('unread', '').lower() == 'true'
        return NotificationRepository.get_user_notifications(
            self.request.user,
            unread_only=unread,
            limit=100,
        )

    @action(detail=True, methods=['post'])
    def read(self, request, pk=None):
        updated = NotificationRepository.mark_as_read(pk, request.user)
        if updated:
            return Response({'status': 'marked as read'})
        return Response({'detail': 'Not found.'}, status=status.HTTP_404_NOT_FOUND)
