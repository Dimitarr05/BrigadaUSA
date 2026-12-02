from django.urls import path

from .views import (
    CommentCreateView,
    PostCreateView,
    PostDeleteView,
    PostDetailView,
    PostListView,
    PostLikeView,
    PostUpdateView,
)

urlpatterns = [
    path("", PostListView.as_view(), name="post_list"),
    path("create/", PostCreateView.as_view(), name="post_create"),
    path("<int:post_pk>/comments/", CommentCreateView.as_view(), name="comment_create"),
    path("<int:pk>/like/", PostLikeView.as_view(), name="post_like"),
    path("<int:pk>/", PostDetailView.as_view(), name="post_detail"),
    path("<int:pk>/edit/", PostUpdateView.as_view(), name="post_update"),
    path("<int:pk>/delete/", PostDeleteView.as_view(), name="post_delete"),
]
