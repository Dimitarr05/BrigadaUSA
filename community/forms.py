from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ("title", "body")
        labels = {
            "title": "Заглавие",
            "body": "Текст на публикацията",
        }
        help_texts = {
            "title": "Избери кратко и ясно заглавие.",
        }
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "За какво ще пишеш?"}),
            "body": forms.Textarea(attrs={"rows": 8, "placeholder": "Сподели своя съвет или история"}),
        }

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        if len(title) < 5:
            raise forms.ValidationError("Заглавието трябва да е поне 5 символа.")
        return title
