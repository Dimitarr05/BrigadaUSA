from django import forms

from .models import Transaction


class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ("title", "transaction_type", "category", "amount", "date", "notes")
        labels = {
            "title": "Описание",
            "transaction_type": "Вид",
            "category": "Категория",
            "amount": "Сума",
            "date": "Дата",
            "notes": "Бележка",
        }
        help_texts = {
            "amount": "Въведи сума в долари.",
        }
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "notes": forms.Textarea(attrs={"rows": 3, "placeholder": "Бележка по желание"}),
        }
