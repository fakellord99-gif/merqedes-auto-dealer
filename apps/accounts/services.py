"""
Accounts services - business logic for registration, profile.
Part of layered architecture: services layer.
"""
from django.contrib.auth import get_user_model
from apps.accounts.repositories import UserRepository, RoleRepository
from apps.core.services import ActivityLogService

User = get_user_model()


class RegistrationService:
    """Handles user registration and profile creation."""

    @staticmethod
    def register(email, password, first_name='', last_name='', phone='', request=None):
        if UserRepository.get_by_email(email):
            raise ValueError('A user with this email already exists.')
        role = RoleRepository.get_customer_role()
        user = UserRepository.create_user(
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            role=role,
        )
        UserRepository.get_or_create_profile(user)
        if request:
            ActivityLogService.log(user, 'register', message=f'Registered {email}', request=request)
        return user


class ProfileService:
    """Handles profile updates."""

    @staticmethod
    def update_profile(user, address=None, date_of_birth=None, avatar=None):
        profile = UserRepository.get_or_create_profile(user)
        if address is not None:
            profile.address = address
        if date_of_birth is not None:
            profile.date_of_birth = date_of_birth
        if avatar is not None:
            profile.avatar = avatar
        profile.save()
        return profile
