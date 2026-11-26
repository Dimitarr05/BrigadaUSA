from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import TripForm
from .models import Trip


class TripListView(LoginRequiredMixin, ListView):
    model = Trip
    template_name = "trips/trip_list.html"
    context_object_name = "trips"

    def get_queryset(self):
        return Trip.objects.filter(user=self.request.user)


class TripCreateView(LoginRequiredMixin, CreateView):
    model = Trip
    form_class = TripForm
    template_name = "trips/trip_form.html"
    success_url = reverse_lazy("trip_list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class TripOwnerMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.get_object().user_id == self.request.user.id


class TripUpdateView(TripOwnerMixin, UpdateView):
    model = Trip
    form_class = TripForm
    template_name = "trips/trip_form.html"
    success_url = reverse_lazy("trip_list")


class TripDeleteView(TripOwnerMixin, DeleteView):
    model = Trip
    template_name = "trips/trip_confirm_delete.html"
    success_url = reverse_lazy("trip_list")
