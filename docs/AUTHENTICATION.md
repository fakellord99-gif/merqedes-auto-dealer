# Authentication, Permissions, and Groups

## Overview

- **Authentication**: Email + password. Web uses Django session; API uses JWT (Simple JWT).
- **Roles**: Each user has one **Role** (Guest, Customer, Manager, Admin). Stored on `User.role`.
- **Groups**: Users can belong to multiple Django **Groups** (e.g. "Customer", "Manager", "Administrator"). Permissions from groups are combined with role permissions.
- **Permissions**: Django’s permission model (`app_label.codename`). A user has a permission if it is granted by:
  - `is_superuser`, or
  - **Role** (Role.permissions), or
  - **Groups** (group.permissions), or
  - **User** (user_permissions).

The custom backend `apps.accounts.backends.RolePermissionBackend` ensures `user.has_perm(...)` includes permissions from the user’s role as well as from Django’s groups and user_permissions.

## Setup

1. Migrate: `python manage.py migrate`
2. Create roles and assign permissions: `python manage.py create_roles`
3. (Optional) Create Django groups with same permissions as roles: `python manage.py create_groups`

## Default role permissions

| Role     | Permissions (summary) |
|----------|------------------------|
| Guest    | None |
| Customer | View cars, create/view own bookings, orders, documents, reviews, notifications |
| Manager  | Customer + change bookings/orders/documents/reviews, view/export reports, view activity/leads |
| Admin    | All permissions for accounts, cars, bookings, orders, documents, reviews, notifications, exports, core |

## Protecting API views (DRF)

- **By permission** (role or group must have the permission):

  ```python
  from apps.accounts.permissions import HasPermission

  class MyView(APIView):
      permission_classes = [IsAuthenticated, HasPermission]
      permission_required = 'bookings.add_testdrivebooking'
  ```

- **Any of several permissions**:

  ```python
  from apps.accounts.permissions import HasAnyPermission

  class ExportAPIView(APIView):
      permission_classes = [IsAuthenticated, HasAnyPermission]
      permissions_required = ['exports.add_exporthistory', 'exports.view_exporthistory']
  ```

- **By role name**:

  ```python
  from apps.accounts.permissions import HasRole
  from apps.accounts.models import Role

  class ManagerOnlyView(APIView):
      permission_classes = [IsAuthenticated, HasRole]
      required_role = Role.RoleName.MANAGER
  ```

## Protecting web (template) views

- **By permission** – use `PermissionRequiredMixin`:

  ```python
  from apps.accounts.permissions import PermissionRequiredMixin

  class ExportReportView(PermissionRequiredMixin, LoginRequiredMixin, TemplateView):
      permission_required = 'exports.add_exporthistory'   # or list for any-of
  ```

- **By role** – use `RoleRequiredMixin`:

  ```python
  from apps.accounts.permissions import RoleRequiredMixin
  from apps.accounts.models import Role

  class ManagerDashboardView(RoleRequiredMixin, LoginRequiredMixin, TemplateView):
      required_roles = [Role.RoleName.MANAGER, Role.RoleName.ADMIN]
  ```

- **Function views** – use Django’s decorator (works with role/group via our backend):

  ```python
  from django.contrib.auth.decorators import permission_required

  @permission_required('bookings.change_testdrivebooking')
  def edit_booking(request, pk):
      ...
  ```

## Admin

- **Users**: In Django admin, you can set **Role** and **Groups** (and optionally **user_permissions**) per user. Both role and groups contribute to `has_perm()`.
- **Roles**: Edit roles and assign permissions via **Role** admin (filter_horizontal for permissions).
- **Groups**: Django’s built-in Group admin; assign permissions there. Run `create_groups` to create Customer/Manager/Administrator groups with the same permissions as the corresponding roles.

## Files

| File | Purpose |
|------|---------|
| `apps/accounts/backends.py` | `RolePermissionBackend` – adds role permissions to `has_perm()` |
| `apps/accounts/permissions.py` | DRF permission classes and web mixins/decorators |
| `apps/accounts/management/commands/create_roles.py` | Create roles and assign default permissions |
| `apps/accounts/management/commands/create_groups.py` | Create Django groups mirroring role permissions |
| `config/settings.py` | `AUTHENTICATION_BACKENDS`, `AUTH_USER_MODEL` |
