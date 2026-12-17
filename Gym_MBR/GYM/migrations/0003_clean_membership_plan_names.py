from django.db import migrations


def clean_membership_plan_names(apps, schema_editor):
    Membership = apps.get_model("GYM", "Membership")
    names = [
        ("Budget Gym - 1 Month", "Budget Gym · 1 Month"),
        ("Mid-range Gym - 1 Month", "Mid-range Gym · 1 Month"),
        ("Budget Gym - 3 Months", "Budget Gym · 3 Months"),
        ("Mid-range Gym - 3 Months", "Mid-range Gym · 3 Months"),
        ("Budget Gym - 6 Months", "Budget Gym · 6 Months"),
        ("Mid-range Gym - 6 Months", "Mid-range Gym · 6 Months"),
        ("Budget Gym - 12 Months", "Budget Gym · 12 Months"),
        ("Mid-range Gym - 12 Months", "Mid-range Gym · 12 Months"),
    ]
    for old_name, new_name in names:
        Membership.objects.filter(mem_name=old_name).update(mem_name=new_name)


def restore_membership_plan_names(apps, schema_editor):
    Membership = apps.get_model("GYM", "Membership")
    names = [
        ("Budget Gym · 1 Month", "Budget Gym - 1 Month"),
        ("Mid-range Gym · 1 Month", "Mid-range Gym - 1 Month"),
        ("Budget Gym · 3 Months", "Budget Gym - 3 Months"),
        ("Mid-range Gym · 3 Months", "Mid-range Gym - 3 Months"),
        ("Budget Gym · 6 Months", "Budget Gym - 6 Months"),
        ("Mid-range Gym · 6 Months", "Mid-range Gym - 6 Months"),
        ("Budget Gym · 12 Months", "Budget Gym - 12 Months"),
        ("Mid-range Gym · 12 Months", "Mid-range Gym - 12 Months"),
    ]
    for old_name, new_name in names:
        Membership.objects.filter(mem_name=old_name).update(mem_name=new_name)


class Migration(migrations.Migration):
    dependencies = [
        ("GYM", "0002_membership_pricing_ranges"),
    ]

    operations = [
        migrations.RunPython(
            clean_membership_plan_names,
            restore_membership_plan_names,
        ),
    ]
