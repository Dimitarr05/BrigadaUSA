from django.test import TestCase
from django.urls import reverse

from .models import JobOffer


class JobOfferApiTests(TestCase):
    def setUp(self):
        self.active_offer = JobOffer.objects.create(
            title="Server",
            employer="Summer Cafe",
            category="restaurant",
            city="Miami",
            state="Florida",
            hourly_pay=15,
            description="Restaurant server position.",
        )
        self.inactive_offer = JobOffer.objects.create(
            title="Old offer",
            employer="Old Cafe",
            category="restaurant",
            city="Miami",
            state="Florida",
            hourly_pay=14,
            description="This offer is no longer active.",
            is_active=False,
        )

    def test_job_list_is_public(self):
        response = self.client.get(reverse("api_job_list"))

        self.assertEqual(response.status_code, 200)

    def test_job_list_contains_only_active_offers(self):
        response = self.client.get(reverse("api_job_list"))
        offer_titles = [offer["title"] for offer in response.json()]

        self.assertEqual(offer_titles, ["Server"])

    def test_job_detail_returns_active_offer(self):
        response = self.client.get(reverse("api_job_detail", args=[self.active_offer.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["title"], "Server")

    def test_job_detail_does_not_return_inactive_offer(self):
        response = self.client.get(reverse("api_job_detail", args=[self.inactive_offer.pk]))

        self.assertEqual(response.status_code, 404)

    def test_job_detail_returns_404_for_missing_offer(self):
        response = self.client.get(reverse("api_job_detail", args=[9999]))

        self.assertEqual(response.status_code, 404)
