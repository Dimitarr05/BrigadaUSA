from django.urls import path

from .views import ProfileDetailView, ProfileUpdateView

urlpatterns = [
    path("edit/", ProfileUpdateView.as_view(), name="profile_update"),
    path("<str:username>/", ProfileDetailView.as_view(), name="profile_detail"),
]
