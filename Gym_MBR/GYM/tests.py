from django.test import TestCase
from django.urls import reverse

from .models import Gym, Membership


class GymMembershipTests(TestCase):
    def setUp(self):
        self.plan = Membership.objects.create(
            mem_name="Standard",
            price=50,
            duration=1,
        )
        self.member = Gym.objects.create(
            name="Alex Member",
            email="alex@example.com",
            age=25,
            city="Pune",
            membership=self.plan,
        )

    def test_dashboard_shows_membership_counts(self):
        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["member_count"], 1)
        self.assertEqual(response.context["active_count"], 1)
        self.assertContains(response, "Alex Member")

    def test_member_search_and_status_filter(self):
        inactive = Gym.objects.create(
            name="Sam Inactive",
            email="sam@example.com",
            age=31,
            city="Mumbai",
            membership=self.plan,
            is_active=False,
        )

        response = self.client.get(
            reverse("member_list"),
            {"q": "Pune", "status": "active"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.member.name)
        self.assertNotContains(response, inactive.name)

    def test_member_form_has_a_membership_plan_dropdown(self):
        response = self.client.get(reverse("member_add"))

        self.assertContains(response, '<select name="membership"')
        self.assertContains(response, "Choose a membership plan")
        self.assertContains(response, "Standard")

    def test_member_can_be_created_and_deleted(self):
        response = self.client.post(
            reverse("member_add"),
            {
                "name": "Jamie New",
                "email": "jamie@example.com",
                "phone": "555-0123",
                "age": 28,
                "city": "Pune",
                "membership": self.plan.pk,
                "joined_on": "2026-12-01",
                "is_active": "on",
            },
        )

        self.assertRedirects(response, reverse("member_list"))
        member = Gym.objects.get(email="jamie@example.com")
        response = self.client.post(reverse("member_delete", args=[member.pk]))

        self.assertRedirects(response, reverse("member_list"))
        self.assertFalse(Gym.objects.filter(pk=member.pk).exists())

    def test_plan_cannot_be_deleted_while_members_use_it(self):
        response = self.client.post(
            reverse("plan_delete", args=[self.plan.pk]),
            follow=True,
        )

        self.assertRedirects(response, reverse("plan_list"))
        self.assertTrue(Membership.objects.filter(pk=self.plan.pk).exists())
        self.assertContains(response, "assigned to members")

    def test_unused_plan_can_be_deleted(self):
        self.member.delete()
        response = self.client.post(reverse("plan_delete", args=[self.plan.pk]))

        self.assertRedirects(response, reverse("plan_list"))
        self.assertFalse(Membership.objects.filter(pk=self.plan.pk).exists())

    def test_plan_page_displays_four_predefined_package_cards(self):
        for key in ("basic", "standard", "premium", "elite"):
            for duration in (1, 3, 6, 12):
                Membership.objects.update_or_create(
                    package_key=key,
                    duration=duration,
                    defaults={
                        "mem_name": f"{key.title()} Package",
                        "is_predefined": True,
                    },
                )

        response = self.client.get(reverse("plan_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Basic Package")
        self.assertContains(response, "Standard Package")
        self.assertContains(response, "Premium Package")
        self.assertContains(response, "Elite Package")
        self.assertContains(response, "Recommended")

    def test_custom_plan_accepts_description_benefits_and_duration(self):
        response = self.client.post(
            reverse("plan_add"),
            {
                "mem_name": "Family Package",
                "description": "Training access for a family.",
                "benefits": "Gym access\nFamily guidance",
                "price": "5000",
                "duration": "3",
            },
        )

        self.assertRedirects(response, reverse("plan_list"))
        plan = Membership.objects.get(mem_name="Family Package")
        self.assertEqual(plan.description, "Training access for a family.")
        self.assertEqual(plan.benefits, "Gym access\nFamily guidance")
        self.assertFalse(plan.is_predefined)
