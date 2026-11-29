from rest_framework import serializers

from .models import JobOffer


class JobOfferSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobOffer
        fields = (
            "id",
            "title",
            "employer",
            "category",
            "city",
            "state",
            "hourly_pay",
            "description",
            "housing_available",
            "housing_weekly_cost",
            "start_date",
            "end_date",
        )
        read_only_fields = fields
