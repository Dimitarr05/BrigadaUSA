from django.conf import settings
from django.db import models


class Trip(models.Model):
    STATUS_CHOICES = [
        ("planning", "Планирам"),
        ("booked", "Резервирано"),
        ("completed", "Завършено"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="trips",
    )
    destination = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="planning")
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["start_date"]

    def __str__(self):
        return self.destination
