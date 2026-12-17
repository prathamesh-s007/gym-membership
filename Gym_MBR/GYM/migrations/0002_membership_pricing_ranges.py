from django.db import migrations, models


def add_membership_pricing_ranges(apps, schema_editor):
    Membership = apps.get_model("GYM", "Membership")
    pricing_ranges = [
        ("Budget Gym - 1 Month", "₹800–1,500", 1),
        ("Mid-range Gym - 1 Month", "₹1,500–3,000", 1),
        ("Budget Gym - 3 Months", "₹2,160–4,050", 3),
        ("Mid-range Gym - 3 Months", "₹4,050–8,100", 3),
        ("Budget Gym - 6 Months", "₹3,840–7,200", 6),
        ("Mid-range Gym - 6 Months", "₹7,200–14,400", 6),
        ("Budget Gym - 12 Months", "₹6,720–12,600", 12),
        ("Mid-range Gym - 12 Months", "₹12,600–25,200", 12),
    ]
    for name, price, duration in pricing_ranges:
        Membership.objects.get_or_create(
            mem_name=name,
            defaults={"price": price, "duration": duration},
        )


def remove_membership_pricing_ranges(apps, schema_editor):
    Membership = apps.get_model("GYM", "Membership")
    names = [
        "Budget Gym - 1 Month",
        "Mid-range Gym - 1 Month",
        "Budget Gym - 3 Months",
        "Mid-range Gym - 3 Months",
        "Budget Gym - 6 Months",
        "Mid-range Gym - 6 Months",
        "Budget Gym - 12 Months",
        "Mid-range Gym - 12 Months",
    ]
    Membership.objects.filter(mem_name__in=names).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("GYM", "0001_initial"),
    ]

    operations = [
        migrations.AlterField(
            model_name="membership",
            name="price",
            field=models.CharField(
                help_text="Price or price range in your local currency",
                max_length=100,
                verbose_name="price",
            ),
        ),
        migrations.RunPython(
            add_membership_pricing_ranges,
            remove_membership_pricing_ranges,
        ),
    ]
