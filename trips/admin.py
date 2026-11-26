from django.contrib import admin

from .models import Trip


@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ("destination", "user", "start_date", "end_date", "status")
    list_filter = ("status", "start_date")
    search_fields = ("destination", "user__username")
