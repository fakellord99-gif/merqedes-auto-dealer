"""Create default roles (Guest, Customer, Manager, Admin) and assign permissions. Run after migrate."""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType

from apps.accounts.models import Role


# Permissions by role: (app_label, codename). Django format: app_label.codename
ROLE_PERMISSIONS = {
    Role.RoleName.GUEST: [],
    Role.RoleName.CUSTOMER: [
        ('cars', 'view_car'), ('cars', 'view_carbrand'), ('cars', 'view_carcategory'), ('cars', 'view_carmodel'),
        ('bookings', 'view_testdrivebooking'), ('bookings', 'add_testdrivebooking'),
        ('orders', 'view_order'), ('orders', 'add_order'),
        ('documents', 'view_document'), ('documents', 'add_document'),
        ('reviews', 'view_review'), ('reviews', 'add_review'),
        ('notifications', 'view_notification'),
    ],
    Role.RoleName.MANAGER: [
        ('cars', 'view_car'), ('cars', 'add_car'), ('cars', 'change_car'), ('cars', 'view_carbrand'),
        ('cars', 'view_carcategory'), ('cars', 'view_carmodel'),
        ('bookings', 'view_testdrivebooking'), ('bookings', 'add_testdrivebooking'), ('bookings', 'change_testdrivebooking'),
        ('orders', 'view_order'), ('orders', 'add_order'), ('orders', 'change_order'),
        ('documents', 'view_document'), ('documents', 'add_document'), ('documents', 'change_document'),
        ('reviews', 'view_review'), ('reviews', 'add_review'), ('reviews', 'change_review'), ('reviews', 'delete_review'),
        ('notifications', 'view_notification'), ('notifications', 'change_notification'),
        ('exports', 'view_exporthistory'), ('exports', 'add_exporthistory'),
        ('core', 'view_activitylog'), ('core', 'view_lead'), ('core', 'change_lead'),
    ],
    # Admin: all permissions for local apps (accounts, cars, bookings, orders, documents, reviews, notifications, exports, core)
    Role.RoleName.ADMIN: None,  # None = add all permissions from these apps
}

ADMIN_APPS = [
    'accounts', 'cars', 'bookings', 'orders', 'documents', 'reviews', 'notifications', 'exports', 'core',
]


class Command(BaseCommand):
    help = 'Create default roles and assign permissions (RBAC)'

    def handle(self, *args, **options):
        for name, display in [
            (Role.RoleName.GUEST, 'Guest'),
            (Role.RoleName.CUSTOMER, 'Customer'),
            (Role.RoleName.MANAGER, 'Manager'),
            (Role.RoleName.ADMIN, 'Administrator'),
        ]:
            role, _ = Role.objects.get_or_create(name=name, defaults={'display_name': display})
            self._assign_permissions(role, name, display)
            self.stdout.write(self.style.SUCCESS(f'Role {display} ok'))
        self.stdout.write(self.style.SUCCESS('Done.'))

    def _assign_permissions(self, role, role_name, display_name):
        perm_specs = ROLE_PERMISSIONS.get(role_name, [])
        if perm_specs is None:
            # Admin: all permissions for our apps
            perms = Permission.objects.filter(content_type__app_label__in=ADMIN_APPS)
            role.permissions.set(perms)
            return
        to_add = []
        for app_label, codename in perm_specs:
            perm = Permission.objects.filter(
                content_type__app_label=app_label,
                codename=codename,
            ).first()
            if perm:
                to_add.append(perm)
            else:
                self.stdout.write(self.style.WARNING(f'  Permission {app_label}.{codename} not found (run migrate?)'))
        role.permissions.set(to_add)
