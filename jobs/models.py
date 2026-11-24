from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models


class JobOffer(models.Model):
    CATEGORY_CHOICES = [
        ("restaurant", "Restaurant"),
        ("hotel", "Hotel"),
        ("retail", "Retail"),
        ("outdoors", "Outdoors"),
        ("other", "Other"),
    ]

    title = models.CharField(max_length=120)
    employer = models.CharField(max_length=120)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=80)
    hourly_pay = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        validators=[MinValueValidator(1)],
    )
    description = models.TextField()
    housing_available = models.BooleanField(default=False)
    housing_weekly_cost = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        null=True,
        blank=True,
    )
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["state", "city", "title"]

    def clean(self):
        if self.start_date and self.end_date and self.end_date < self.start_date:
            raise ValidationError({"end_date": "End date must be after the start date."})

    def __str__(self):
        return f"{self.title} - {self.employer}"
