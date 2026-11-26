from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


class Transaction(models.Model):
    TYPE_CHOICES = [
        ("income", "Приход"),
        ("expense", "Разход"),
    ]

    CATEGORY_CHOICES = [
        ("salary", "Заплата"),
        ("tips","Бакшиши"),
        ("bonus", "Бонуси"),
        ("housing", "Жилище"),
        ("food", "Храна"),
        ("transport", "Транспорт"),
        ("other", "Друго"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="budget_transactions",
    )
    title = models.CharField(max_length=100)
    transaction_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    amount = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0.01, message="Сумата трябва да е по-голяма от 0")],
    )
    date = models.DateField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return self.title
