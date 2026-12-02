from django.test import TestCase, override_settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.urls import reverse

from .models import Post


@override_settings(CELERY_TASK_ALWAYS_EAGER=True)
class CommunityPermissionTests(TestCase):
    def setUp(self):
        self.member_group = Group.objects.get(name="Участници")
        self.member = get_user_model().objects.create_user(
            username="member",
            password="test-password-123",
        )
        self.member.groups.add(self.member_group)
        self.owner = get_user_model().objects.create_user(
            username="owner",
            password="test-password-123",
        )
        self.other_user = get_user_model().objects.create_user(
            username="other",
            password="test-password-123",
        )
        self.post = Post.objects.create(
            author=self.owner,
            title="Summer advice",
            body="Some advice for the summer.",
        )

    def test_registration_adds_user_to_member_group(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "newstudent",
                "email": "student@example.com",
                "display_name": "New Student",
                "password1": "SandyBeach!2027",
                "password2": "SandyBeach!2027",
            },
        )
        new_user = get_user_model().objects.get(username="newstudent")

        self.assertEqual(response.status_code, 302)
        self.assertTrue(new_user.groups.filter(name="Участници").exists())

    def test_member_can_create_post(self):
        self.client.force_login(self.member)
        response = self.client.post(
            reverse("post_create"),
            {"title": "My summer", "body": "My summer work experience."},
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(Post.objects.filter(author=self.member, title="My summer").exists())

    def test_user_without_group_cannot_create_post(self):
        self.client.force_login(self.other_user)
        response = self.client.post(
            reverse("post_create"),
            {"title": "My summer", "body": "My summer work experience."},
        )

        self.assertEqual(response.status_code, 403)
        self.assertFalse(Post.objects.filter(author=self.other_user).exists())

    def test_owner_can_open_post_edit_page(self):
        self.client.force_login(self.owner)
        response = self.client.get(reverse("post_update", args=[self.post.pk]))

        self.assertEqual(response.status_code, 200)

    def test_user_cannot_edit_another_users_post(self):
        self.client.force_login(self.other_user)
        response = self.client.get(reverse("post_update", args=[self.post.pk]))

        self.assertEqual(response.status_code, 403)
