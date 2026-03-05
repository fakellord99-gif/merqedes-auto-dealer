"""
Create Django Group objects (Customer, Manager, Admin) and assign same permissions as roles.
Users can get permissions via Role (single) or via Group (multiple groups supported).
Run after create_roles.
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission

from apps.accounts.models import Role


# Map Django Group name -> same permission set as Role
GROUP_ROLE_MAP = {
    'Customer': Role.RoleName.CUSTOMER,
    'Manager': Role.RoleName.MANAGER,
    'Administrator': Role.RoleName.ADMIN,
}


class Command(BaseCommand):
    help = 'Create Django groups (Customer, Manager, Administrator) with same permissions as roles'

    def handle(self, *args, **options):
        for group_name, role_name in GROUP_ROLE_MAP.items():
            role = Role.objects.filter(name=role_name).first()
            if not role:
                self.stdout.write(self.style.WARNING(f'Role {role_name} not found. Run create_roles first.'))
                continue
            group, created = Group.objects.get_or_create(name=group_name)
            group.permissions.set(role.permissions.all())
            self.stdout.write(self.style.SUCCESS(f'Group {group_name} ok (permissions: {group.permissions.count()})'))
        self.stdout.write(self.style.SUCCESS('Done.'))
