from django.contrib.auth.models import Group
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import RegisterForm

# Create your views here.

class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = "accounts/register.html"
    success_url = reverse_lazy("login")

    def form_valid(self, form):
        response = super().form_valid(form)
        member_group = Group.objects.get(name="Участници")
        self.object.groups.add(member_group)
        return response
