from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import JobOffer


class JobOfferTests(TestCase):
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

    def test_website_job_list_shows_active_offers(self):
        response = self.client.get(reverse("job_list"))

        self.assertContains(response, "Server")
        self.assertNotContains(response, "Old offer")

    def test_job_search_finds_offer_by_city(self):
        response = self.client.get(reverse("job_list"), {"q": "Miami"})

        self.assertContains(response, "Server")

    def test_job_list_can_filter_by_category(self):
        hotel_offer = JobOffer.objects.create(
            title="Hotel Cleaner",
            employer="Ocean Hotel",
            category="hotel",
            city="Miami",
            state="Florida",
            hourly_pay=14,
            description="Hotel cleaner position.",
        )
        response = self.client.get(reverse("job_list"), {"category": "hotel"})

        self.assertContains(response, hotel_offer.title)
        self.assertNotContains(response, self.active_offer.title)

    def test_anonymous_user_cannot_save_offer(self):
        response = self.client.post(reverse("save_job", args=[self.active_offer.pk]))

        self.assertEqual(response.status_code, 302)

    def test_user_can_save_and_remove_offer(self):
        user = get_user_model().objects.create_user(username="student", password="pass12345")
        self.client.login(username="student", password="pass12345")
        save_url = reverse("save_job", args=[self.active_offer.pk])

        self.client.post(save_url)
        self.assertEqual(user.saved_jobs.count(), 1)

        self.client.post(save_url)
        self.assertEqual(user.saved_jobs.count(), 0)
