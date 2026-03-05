"""
Reviews app - Review.
"""
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator


class Review(models.Model):
    """Customer review for a car."""
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews',
        db_index=True
    )
    car = models.ForeignKey(
        'cars.Car',
        on_delete=models.CASCADE,
        related_name='reviews',
        db_index=True
    )
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        db_index=True
    )
    title = models.CharField(max_length=200, blank=True)
    text = models.TextField(blank=True)
    is_approved = models.BooleanField(default=False, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'reviews_review'
        verbose_name = 'Review'
        verbose_name_plural = 'Reviews'
        unique_together = [['user', 'car']]
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['car', 'is_approved']),
        ]

    def __str__(self):
        return f"Review by {self.user} for {self.car} ({self.rating} stars)"
