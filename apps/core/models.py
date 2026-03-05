"""
Core models - ActivityLog, Lead, Promotion.
Part of the layered architecture: models layer.
"""
from django.db import models
from django.conf import settings
from django.utils import timezone


class ActivityLog(models.Model):
    """
    Audit log for user actions. Used for security and compliance.
    Stores action type, user, timestamp, and optional metadata.
    """
    class ActionType(models.TextChoices):
        LOGIN = 'login', 'Login'
        LOGOUT = 'logout', 'Logout'
        REGISTER = 'register', 'Registration'
        VIEW = 'view', 'View'
        CREATE = 'create', 'Create'
        UPDATE = 'update', 'Update'
        DELETE = 'delete', 'Delete'
        EXPORT = 'export', 'Export'
        UPLOAD = 'upload', 'Upload'
        BOOKING = 'booking', 'Booking'
        ORDER = 'order', 'Order'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='activity_logs',
        db_index=True
    )
    action = models.CharField(max_length=20, choices=ActionType.choices, db_index=True)
    model_name = models.CharField(max_length=100, blank=True, db_index=True)
    object_id = models.PositiveIntegerField(null=True, blank=True)
    message = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.CharField(max_length=500, blank=True)
    created_at = models.DateTimeField(default=timezone.now, db_index=True)

    class Meta:
        db_table = 'core_activitylog'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'action']),
            models.Index(fields=['created_at', 'action']),
        ]
        verbose_name = 'Activity Log'
        verbose_name_plural = 'Activity Logs'

    def __str__(self):
        return f"{self.get_action_display()} by {self.user} at {self.created_at}"


class Lead(models.Model):
    """
    Contact/inquiry from website or showroom (sales lead).
    """
    class Status(models.TextChoices):
        NEW = 'new', 'New'
        CONTACTED = 'contacted', 'Contacted'
        QUALIFIED = 'qualified', 'Qualified'
        LOST = 'lost', 'Lost'
        WON = 'won', 'Won'

    class Source(models.TextChoices):
        WEBSITE = 'website', 'Website'
        SHOWROOM = 'showroom', 'Showroom'
        PHONE = 'phone', 'Phone'
        REFERRAL = 'referral', 'Referral'

    name = models.CharField(max_length=200, db_index=True)
    email = models.EmailField(db_index=True)
    phone = models.CharField(max_length=20, blank=True)
    source = models.CharField(
        max_length=20,
        choices=Source.choices,
        default=Source.WEBSITE,
        db_index=True
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
        db_index=True
    )
    message = models.TextField(blank=True)
    car_model = models.ForeignKey(
        'cars.CarModel',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='leads',
        db_index=True
    )
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_leads',
        db_index=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'core_lead'
        verbose_name = 'Lead'
        verbose_name_plural = 'Leads'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status', 'source']),
        ]

    def __str__(self):
        return f"{self.name} ({self.email}) - {self.get_status_display()}"


class Promotion(models.Model):
    """
    Marketing promotion or offer (discounts, campaigns).
    """
    class Status(models.TextChoices):
        DRAFT = 'draft', 'Draft'
        ACTIVE = 'active', 'Active'
        EXPIRED = 'expired', 'Expired'

    title = models.CharField(max_length=200, db_index=True)
    slug = models.SlugField(unique=True, max_length=200)
    description = models.TextField(blank=True)
    discount_percent = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text='Optional percentage discount'
    )
    fixed_discount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
        help_text='Optional fixed amount discount'
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT,
        db_index=True
    )
    starts_at = models.DateTimeField(db_index=True)
    ends_at = models.DateTimeField(db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'core_promotion'
        verbose_name = 'Promotion'
        verbose_name_plural = 'Promotions'
        ordering = ['-starts_at']
        indexes = [
            models.Index(fields=['status', 'starts_at', 'ends_at']),
        ]

    def __str__(self):
        return f"{self.title} ({self.get_status_display()})"
