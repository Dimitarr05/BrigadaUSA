from django import forms

from accounts.models import User


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("display_name",)
        labels = {
            "display_name": "Публично име",
        }
        help_texts = {
            "display_name": "Това име ще се показва до публикациите ти.",
        }
        widgets = {
            "display_name": forms.TextInput(
                attrs={"placeholder": "Например: Димитър"}
            ),
        }
