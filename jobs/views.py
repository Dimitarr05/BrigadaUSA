from django.db.models import Q
from django.views.generic import DetailView, ListView

from .models import JobOffer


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
        return context


class JobOfferDetailView(DetailView):
    model = JobOffer
    template_name = "jobs/job_detail.html"
    context_object_name = "job_offer"

    def get_queryset(self):
        return JobOffer.objects.filter(is_active=True)
