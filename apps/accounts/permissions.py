"""
Permission classes for DRF and mixins/decorators for web views.
Uses Role + Django Groups via has_perm() (RolePermissionBackend).
"""
from django.contrib.auth.mixins import UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from django.contrib import messages
from rest_framework.permissions import BasePermission

from apps.accounts.models import Role


# --- DRF permission classes ---


class HasPermission(BasePermission):
    """
    Allow access if the user has the given Django permission (from role, group, or user).
    Usage: permission_classes = [HasPermission]
    Set .permission_required on the view, e.g. permission_required = 'bookings.add_testdrivebooking'.
    """
    def get_permission_required(self, view):
        return getattr(view, 'permission_required', None)

    def has_permission(self, request, view):
        perm = self.get_permission_required(view)
        if not perm:
            return False
        return request.user.is_authenticated and request.user.has_perm(perm)


class HasAnyPermission(BasePermission):
    """Allow if user has any of the given permissions."""
    def get_permissions_required(self, view):
        return getattr(view, 'permissions_required', [])

    def has_permission(self, request, view):
        perms = self.get_permissions_required(view)
        if not perms:
            return False
        if not request.user.is_authenticated:
            return False
        return any(request.user.has_perm(p) for p in perms)


class HasRole(BasePermission):
    """
    Allow access if the user's role name matches.
    Set .required_role on the view, e.g. required_role = Role.RoleName.MANAGER.
    """
    def get_required_role(self, view):
        return getattr(view, 'required_role', None)

    def has_permission(self, request, view):
        role_name = self.get_required_role(view)
        if not role_name:
            return False
        if not request.user.is_authenticated or not request.user.role:
            return False
        return request.user.role.name == role_name


class IsStaffOrReadOnly(BasePermission):
    """Allow write (POST/PUT/PATCH/DELETE) only for staff; others read-only."""
    def has_permission(self, request, view):
        if request.method in ('GET', 'HEAD', 'OPTIONS'):
            return True
        return request.user.is_authenticated and request.user.is_staff


# --- Web (template) mixins and decorators ---


class PermissionRequiredMixin(UserPassesTestMixin):
    """
    CBV mixin: require Django permission (from role/group).
    Set permission_required on the view (string or list of strings; list = any of).
    """
    permission_required = None
    raise_exception = False  # if True, raise PermissionDenied; else redirect to login

    def get_permission_required(self):
        p = self.permission_required
        return (p,) if isinstance(p, str) else (p or ())

    def test_func(self):
        perms = self.get_permission_required()
        if not perms:
            return True
        return self.request.user.is_authenticated and any(
            self.request.user.has_perm(perm) for perm in perms
        )

    def handle_no_permission(self):
        if self.raise_exception:
            raise PermissionDenied
        messages.error(self.request, 'You do not have permission to view this page.')
        return redirect('login')


class RoleRequiredMixin(UserPassesTestMixin):
    """
    CBV mixin: require one of the given role names.
    Set required_roles on the view, e.g. required_roles = [Role.RoleName.MANAGER, Role.RoleName.ADMIN].
    """
    required_roles = None
    raise_exception = False

    def get_required_roles(self):
        r = self.required_roles
        if r is None:
            return ()
        return (r,) if isinstance(r, str) else r

    def test_func(self):
        roles = self.get_required_roles()
        if not roles:
            return True
        if not self.request.user.is_authenticated or not self.request.user.role:
            return False
        return self.request.user.role.name in roles

    def handle_no_permission(self):
        if self.raise_exception:
            raise PermissionDenied
        messages.error(self.request, 'This page is restricted to certain roles.')
        return redirect('login')


def permission_required(perm, login_url=None, raise_exception=False):
    """
    Decorator for function views: require Django permission.
    Usage: @permission_required('bookings.add_testdrivebooking')
    """
    from django.contrib.auth.decorators import user_passes_test

    def check(user):
        return user.is_authenticated and user.has_perm(perm)

    decorator = user_passes_test(check, login_url=login_url)
    return decorator
