from django import forms

from .models import JobOffer


class JobSearchForm(forms.Form):
    q = forms.CharField(
        required=False,
        label="Позиция или град",
        widget=forms.TextInput(
            attrs={"type": "search", "placeholder": "Например: сервитьор, Miami"}
        ),
    )
    category = forms.ChoiceField(
        required=False,
        label="Вид работа",
        choices=[("", "Всички видове")] + JobOffer.CATEGORY_CHOICES,
    )
