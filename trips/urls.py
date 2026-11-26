from django.urls import path

from .views import TripCreateView, TripDeleteView, TripListView, TripUpdateView

urlpatterns = [
    path("", TripListView.as_view(), name="trip_list"),
    path("add/", TripCreateView.as_view(), name="trip_create"),
    path("<int:pk>/edit/", TripUpdateView.as_view(), name="trip_update"),
    path("<int:pk>/delete/", TripDeleteView.as_view(), name="trip_delete"),
]
