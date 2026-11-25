from django.db.models import Q
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.views.generic import DetailView, ListView

from .models import JobOffer, SavedJob


class JobOfferListView(ListView):
    model = JobOffer
    template_name = "jobs/job_list.html"
    context_object_name = "job_offers"

    def get_queryset(self):
        queryset = JobOffer.objects.filter(is_active=True)
        search_query = self.request.GET.get("q", "")
        category = self.request.GET.get("category", "")

        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query)
                | Q(employer__icontains=search_query)
                | Q(city__icontains=search_query)
                | Q(state__icontains=search_query)
            )

        if category:
            queryset = queryset.filter(category=category)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = JobOffer.CATEGORY_CHOICES
        if self.request.user.is_authenticated:
            context["saved_job_ids"] = list(
                SavedJob.objects.filter(user=self.request.user).values_list(
                    "job_offer_id",
                    flat=True,
                )
            )
        else:
            context["saved_job_ids"] = []
        return context


class JobOfferDetailView(DetailView):
    model = JobOffer
    template_name = "jobs/job_detail.html"
    context_object_name = "job_offer"

    def get_queryset(self):
        return JobOffer.objects.filter(is_active=True)


class SavedJobView(LoginRequiredMixin, View):
    def post(self, request, pk):
        job_offer = get_object_or_404(JobOffer, pk=pk, is_active=True)
        saved_job, created = SavedJob.objects.get_or_create(
            user=request.user,
            job_offer=job_offer,
        )

        if not created:
            saved_job.delete()

        return redirect("job_list")
