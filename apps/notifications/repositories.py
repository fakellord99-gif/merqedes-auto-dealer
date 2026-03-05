"""Notifications repository."""


class NotificationRepository:
    @staticmethod
    def get_user_notifications(user, unread_only=False, limit=50):
        from apps.notifications.models import Notification
        qs = Notification.objects.filter(user=user).order_by('-created_at')[:limit]
        if unread_only:
            qs = qs.filter(is_read=False)
        return qs

    @staticmethod
    def mark_as_read(notification_id, user):
        from apps.notifications.models import Notification
        return Notification.objects.filter(pk=notification_id, user=user).update(is_read=True)

    @staticmethod
    def create(user, notification_type, title, message='', link=''):
        from apps.notifications.models import Notification
        return Notification.objects.create(
            user=user,
            notification_type=notification_type,
            title=title,
            message=message,
            link=link,
        )
