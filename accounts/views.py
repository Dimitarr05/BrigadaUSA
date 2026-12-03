from django.contrib import messages
from django.contrib.auth.models import Group
from django.urls import reverse_lazy
from django.views.generic import CreateView
from kombu.exceptions import OperationalError

from .forms import RegisterForm
from .tasks import send_welcome_email

# Create your views here.

class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = "accounts/register.html"
    success_url = reverse_lazy("login")

    def form_valid(self, form):
        response = super().form_valid(form)
        member_group = Group.objects.get(name="Участници")
        self.object.groups.add(member_group)
        try:
            send_welcome_email.delay(self.object.pk)
        except OperationalError:
            messages.warning(
                self.request,
                "Профилът е създаден, но приветстващият имейл не може да бъде изпратен.",
            )
        return response
