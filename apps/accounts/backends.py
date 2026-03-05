"""
Custom auth backends - role-aware permission checking.
Django's ModelBackend handles groups and user_permissions; this backend
adds permissions from the user's Role so has_perm() works for RBAC.
"""
from django.contrib.auth.backends import ModelBackend


class RolePermissionBackend(ModelBackend):
    """
    Adds permissions from User.role to Django's permission checks.
    User.has_perm() will succeed if the permission is granted by:
    - is_superuser, or
    - user's role (Role.permissions), or
    - user's groups (Django Group), or
    - user's user_permissions (direct).
    """

    def get_all_permissions(self, user_obj, obj=None):
        if user_obj.is_anonymous or not user_obj.is_active:
            return set()
        # Start with default (groups + user_permissions)
        perms = super().get_all_permissions(user_obj, obj)
        # Add permissions from the user's role
        if user_obj.role_id:
            try:
                role = user_obj.role
                if role:
                    for perm in role.permissions.all():
                        perms.add(f"{perm.content_type.app_label}.{perm.codename}")
            except Exception:
                pass
        return perms
