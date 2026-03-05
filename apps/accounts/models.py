"""
Accounts app - User, UserProfile, Role.
Uses Django's built-in Permission; custom Role for RBAC.
"""
from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager, Permission
from django.utils.translation import gettext_lazy as _


class Role(models.Model):
    """
    Role for RBAC. Maps to business roles: Guest, Customer, Manager, Admin.
    Permissions are linked via M2M to Django's Permission model.
    """
    class RoleName(models.TextChoices):
        GUEST = 'guest', 'Guest'
        CUSTOMER = 'customer', 'Customer'
        MANAGER = 'manager', 'Manager'
        ADMIN = 'admin', 'Admin'

    name = models.CharField(max_length=50, choices=RoleName.choices, unique=True, db_index=True)
    display_name = models.CharField(max_length=100)
    permissions = models.ManyToManyField(
        Permission,
        blank=True,
        related_name='roles',
        db_table='accounts_role_permissions'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'accounts_role'
        verbose_name = 'Role'
        verbose_name_plural = 'Roles'

    def __str__(self):
        return self.display_name


class UserManager(BaseUserManager):
    """Custom manager for User with email as identifier."""
    use_in_migrations = True

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError(_('Email is required'))
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        if extra_fields.get('is_staff') is not True:
            raise ValueError(_('Superuser must have is_staff=True.'))
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(_('Superuser must have is_superuser=True.'))
        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    """
    Custom User model. Email as USERNAME_FIELD for login.
    """
    username = None
    email = models.EmailField(_('email address'), unique=True, db_index=True)
    role = models.ForeignKey(
        Role,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='users',
        db_index=True
    )
    phone = models.CharField(max_length=20, blank=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = UserManager()

    class Meta:
        db_table = 'accounts_user'
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def __str__(self):
        return self.email

    @property
    def is_customer(self):
        return self.role and self.role.name == Role.RoleName.CUSTOMER

    @property
    def is_manager(self):
        return self.role and self.role.name == Role.RoleName.MANAGER

    @property
    def is_admin_role(self):
        return self.role and self.role.name == Role.RoleName.ADMIN


class UserProfile(models.Model):
    """
    Extended profile for User. OneToOne with User.
    """
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile',
        primary_key=True
    )
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    address = models.TextField(blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'accounts_userprofile'
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'

    def __str__(self):
        return f"Profile of {self.user.email}"
