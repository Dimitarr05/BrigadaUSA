from django import forms

from .models import Comment, Post


class PostForm(forms.ModelForm):
    author_name = forms.CharField(label="Автор", disabled=True, required=False)

    class Meta:
        model = Post
        fields = ("author_name", "title", "body", "image")
        labels = {
            "title": "Заглавие",
            "body": "Текст на публикацията",
            "image": "Снимка",
        }
        help_texts = {
            "title": "Избери кратко и ясно заглавие.",
            "image": "Снимката не е задължителна.",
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


class CommentForm(forms.ModelForm):
    author_name = forms.CharField(label="Автор", disabled=True, required=False)

    class Meta:
        model = Comment
        fields = ("author_name", "body")
        labels = {
            "body": "",
        }
        widgets = {
            "body": forms.Textarea(
                attrs={
                    "rows": 4,
                    "placeholder": "Напиши коментар...",
                }
            ),
        }

    def clean_body(self):
        body = self.cleaned_data["body"].strip()
        if len(body) < 3:
            raise forms.ValidationError("Коментарът трябва да е поне 3 символа.")
        return body
