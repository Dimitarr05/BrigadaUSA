from django.contrib import admin
from .models import JobOffer


@admin.register(JobOffer)
class JobOfferAdmin(admin.ModelAdmin):
    list_display = ("title", "employer", "city", "state", "hourly_pay", "housing_available", "is_active")
    list_filter = ("category", "state", "housing_available", "is_active")
    search_fields = ("title", "employer", "city", "state")
