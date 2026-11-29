from django.urls import path

from .api_views import JobOfferDetailAPIView, JobOfferListAPIView

urlpatterns = [
    path("", JobOfferListAPIView.as_view(), name="api_job_list"),
    path("<int:pk>/", JobOfferDetailAPIView.as_view(), name="api_job_detail"),
]
