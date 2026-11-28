from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import CommentForm, PostForm
from .models import Comment, Post


class PostListView(ListView):
    model = Post
    template_name = "community/post_list.html"
    context_object_name = "posts"


class PostDetailView(DetailView):
    model = Post
    template_name = "community/post_detail.html"
    context_object_name = "post"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["comment_form"] = CommentForm()
        return context


class CommentCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Comment
    form_class = CommentForm
    template_name = "community/post_detail.html"
    permission_required = "community.add_comment"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["post"] = get_object_or_404(Post, pk=self.kwargs["post_pk"])
        context["comment_form"] = context["form"]
        return context

    def form_valid(self, form):
        form.instance.post = get_object_or_404(Post, pk=self.kwargs["post_pk"])
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return self.object.post.get_absolute_url()


class PostCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = "community/post_form.html"
    permission_required = "community.add_post"

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class PostOwnerMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return (
            self.get_object().author_id == self.request.user.id
            or self.request.user.has_perm(self.permission_required)
        )


class PostUpdateView(PostOwnerMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = "community/post_form.html"
    permission_required = "community.change_post"


class PostDeleteView(PostOwnerMixin, DeleteView):
    model = Post
    template_name = "community/post_confirm_delete.html"
    success_url = reverse_lazy("post_list")
    permission_required = "community.delete_post"
