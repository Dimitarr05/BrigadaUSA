from django.contrib import admin
from .models import JobOffer, SavedJob


@admin.register(JobOffer)
class JobOfferAdmin(admin.ModelAdmin):
    list_display = ("title", "employer", "city", "state", "hourly_pay", "housing_available", "is_active")
    list_filter = ("category", "state", "housing_available", "is_active")
    search_fields = ("title", "employer", "city", "state")


@admin.register(SavedJob)
class SavedJobAdmin(admin.ModelAdmin):
    list_display = ("user", "job_offer", "created_at")
    search_fields = ("user__username", "job_offer__title")
