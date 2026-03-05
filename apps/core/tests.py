"""Core app tests - ActivityLog."""
import pytest
from apps.core.models import ActivityLog
from apps.core.services import ActivityLogService


@pytest.mark.django_db
class TestActivityLog:
    def test_log_creation(self, user):
        log = ActivityLogService.log(user, ActivityLog.ActionType.LOGIN, message='Test login')
        assert log.user == user
        assert log.action == ActivityLog.ActionType.LOGIN
        assert log.message == 'Test login'
        assert ActivityLog.objects.filter(user=user).count() == 1
