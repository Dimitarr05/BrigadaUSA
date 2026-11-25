from django.urls import path

from .views import JobOfferDetailView, JobOfferListView, SavedJobView

urlpatterns = [
    path("", JobOfferListView.as_view(), name="job_list"),
    path("<int:pk>/save/", SavedJobView.as_view(), name="save_job"),
    path("<int:pk>/", JobOfferDetailView.as_view(), name="job_detail"),
]
