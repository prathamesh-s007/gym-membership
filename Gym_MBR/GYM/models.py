from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.urls import reverse
from django.utils import timezone


class Membership(models.Model):
    mem_name = models.CharField("plan name", max_length=100)
    price = models.CharField(
        "price",
        max_length=100,
        blank=True,
        help_text="Price or price range in your local currency",
    )
    duration = models.PositiveIntegerField(help_text="Duration in months")
    description = models.TextField("description", blank=True)
    benefits = models.TextField(
        "benefits",
        blank=True,
        help_text="Enter one benefit per line",
    )
    is_predefined = models.BooleanField("predefined package", default=False)
    package_key = models.CharField(
        "package",
        max_length=20,
        blank=True,
        choices=[
            ("basic", "Basic Package"),
            ("standard", "Standard Package"),
            ("premium", "Premium Package"),
            ("elite", "Elite Package"),
        ],
    )

    class Meta:
        ordering = ["price", "mem_name"]
        verbose_name_plural = "membership plans"

    def __str__(self):
        return self.mem_name


class Gym(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    age = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(13), MaxValueValidator(100)]
    )
    city = models.CharField(max_length=100)
    membership = models.ForeignKey(
        Membership,
        on_delete=models.PROTECT,
        related_name="members",
    )
    joined_on = models.DateField(default=timezone.localdate)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "gym member"
        verbose_name_plural = "gym members"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("member_list")
