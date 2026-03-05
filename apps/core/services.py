"""
Core services - Activity logging service.
Part of layered architecture: services layer.
"""
from django.conf import settings


class ActivityLogService:
    """Service for recording user actions to ActivityLog."""

    @staticmethod
    def log(user, action, model_name='', object_id=None, message='', request=None):
        """Create an activity log entry."""
        from apps.core.models import ActivityLog

        ip = None
        user_agent = ''
        if request:
            ip = _get_client_ip(request)
            user_agent = request.META.get('HTTP_USER_AGENT', '')[:500]

        return ActivityLog.objects.create(
            user=user,
            action=action,
            model_name=model_name,
            object_id=object_id,
            message=message,
            ip_address=ip,
            user_agent=user_agent,
        )


def _get_client_ip(request):
    """Extract client IP from request."""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        return x_forwarded_for.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR')
