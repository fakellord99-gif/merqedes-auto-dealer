"""
Accounts repositories - data access layer.
Encapsulates queries for User, UserProfile, Role.
Uses select_related/prefetch_related for optimization.
"""
from django.contrib.auth import get_user_model

User = get_user_model()


class UserRepository:
    """Repository for User and UserProfile access."""

    @staticmethod
    def get_by_id(user_id):
        return User.objects.select_related('role', 'profile').filter(pk=user_id).first()

    @staticmethod
    def get_by_email(email):
        return User.objects.select_related('role', 'profile').filter(email__iexact=email).first()

    @staticmethod
    def create_user(email, password, **extra):
        return User.objects.create_user(email=email, password=password, **extra)

    @staticmethod
    def get_or_create_profile(user):
        from apps.accounts.models import UserProfile
        profile, _ = UserProfile.objects.get_or_create(user=user)
        return profile


class RoleRepository:
    """Repository for Role access."""

    @staticmethod
    def get_by_name(name):
        from apps.accounts.models import Role
        return Role.objects.prefetch_related('permissions').filter(name=name).first()

    @staticmethod
    def get_customer_role():
        from apps.accounts.models import Role
        return Role.objects.filter(name=Role.RoleName.CUSTOMER).first()

    @staticmethod
    def get_all_roles():
        from apps.accounts.models import Role
        return Role.objects.prefetch_related('permissions').all()
