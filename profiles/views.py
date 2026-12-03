from django.contrib.auth import get_user_model
from django.views.generic import DetailView

from community.models import Post


class ProfileDetailView(DetailView):
    model = get_user_model()
    template_name = "profiles/profile_detail.html"
    context_object_name = "profile"
    slug_field = "username"
    slug_url_kwarg = "username"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["posts"] = Post.objects.filter(author=self.object)
        return context
