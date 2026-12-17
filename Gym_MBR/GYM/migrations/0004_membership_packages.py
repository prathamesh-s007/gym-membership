from django.db import migrations, models


PACKAGE_DATA = {
    "basic": (
        "Basic Package",
        "Essential gym access for a consistent fitness routine.",
        "Gym access\nBasic workout equipment\nGeneral workout guidance\nStandard membership benefits",
    ),
    "standard": (
        "Standard Package",
        "Balanced support for regular training and progress.",
        "Full gym access\nWorkout equipment\nPersonal workout guidance\nFitness progress tracking",
    ),
    "premium": (
        "Premium Package",
        "Expert support and a plan built around your goals.",
        "Full gym access\nPersonal trainer assistance\nCustomized workout plan\nFitness progress tracking\nDiet guidance",
    ),
    "elite": (
        "Elite Package",
        "The complete premium training experience.",
        "Full gym access\nDedicated personal trainer\nCustomized workout and diet plans\nPriority training sessions\nBody composition tracking\nPremium member benefits",
    ),
}


def add_membership_packages(apps, schema_editor):
    Membership = apps.get_model("GYM", "Membership")
    old_budget = Membership.objects.filter(mem_name__startswith="Budget Gym")
    old_premium = Membership.objects.filter(mem_name__startswith="Mid-range Gym")

    for plan in old_budget:
        name, description, benefits = PACKAGE_DATA["basic"]
        plan.mem_name = name
        plan.description = description
        plan.benefits = benefits
        plan.is_predefined = True
        plan.package_key = "basic"
        plan.save(update_fields=[
            "mem_name", "description", "benefits", "is_predefined", "package_key"
        ])

    for plan in old_premium:
        name, description, benefits = PACKAGE_DATA["premium"]
        plan.mem_name = name
        plan.description = description
        plan.benefits = benefits
        plan.is_predefined = True
        plan.package_key = "premium"
        plan.save(update_fields=[
            "mem_name", "description", "benefits", "is_predefined", "package_key"
        ])

    for key in ("basic", "standard", "premium", "elite"):
        name, description, benefits = PACKAGE_DATA[key]
        for duration in (1, 3, 6, 12):
            if Membership.objects.filter(
                package_key=key,
                duration=duration,
            ).exists():
                continue
            Membership.objects.create(
                mem_name=name,
                price="",
                duration=duration,
                description=description,
                benefits=benefits,
                is_predefined=True,
                package_key=key,
            )


def remove_membership_packages(apps, schema_editor):
    Membership = apps.get_model("GYM", "Membership")
    Membership.objects.filter(is_predefined=True).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("GYM", "0003_clean_membership_plan_names"),
    ]

    operations = [
        migrations.AlterField(
            model_name="membership",
            name="mem_name",
            field=models.CharField(max_length=100, verbose_name="plan name"),
        ),
        migrations.AlterField(
            model_name="membership",
            name="price",
            field=models.CharField(
                blank=True,
                help_text="Price or price range in your local currency",
                max_length=100,
                verbose_name="price",
            ),
        ),
        migrations.AddField(
            model_name="membership",
            name="benefits",
            field=models.TextField(
                blank=True,
                help_text="Enter one benefit per line",
                verbose_name="benefits",
            ),
        ),
        migrations.AddField(
            model_name="membership",
            name="description",
            field=models.TextField(blank=True, verbose_name="description"),
        ),
        migrations.AddField(
            model_name="membership",
            name="is_predefined",
            field=models.BooleanField(default=False, verbose_name="predefined package"),
        ),
        migrations.AddField(
            model_name="membership",
            name="package_key",
            field=models.CharField(
                blank=True,
                choices=[
                    ("basic", "Basic Package"),
                    ("standard", "Standard Package"),
                    ("premium", "Premium Package"),
                    ("elite", "Elite Package"),
                ],
                max_length=20,
                verbose_name="package",
            ),
        ),
        migrations.RunPython(
            add_membership_packages,
            remove_membership_packages,
        ),
    ]
