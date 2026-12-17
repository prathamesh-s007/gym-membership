from django import forms
from django.db.models import Case, IntegerField, Value, When

from .models import Gym, Membership


class StyledModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs["class"] = "checkbox-input"
            else:
                field.widget.attrs["class"] = "form-control"


class MembershipChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, obj):
        return f"{obj.mem_name.replace(' · ', ' – ')} — {obj.price}"


class GymForm(StyledModelForm):
    membership = MembershipChoiceField(
        queryset=Membership.objects.all().order_by(
            Case(
                *[
                    When(mem_name=name, then=Value(index))
                    for index, name in enumerate([
                        "Budget Gym · 1 Month",
                        "Budget Gym · 3 Months",
                        "Budget Gym · 6 Months",
                        "Budget Gym · 12 Months",
                        "Mid-range Gym · 1 Month",
                        "Mid-range Gym · 3 Months",
                        "Mid-range Gym · 6 Months",
                        "Mid-range Gym · 12 Months",
                    ])
                ],
                default=Value(8),
                output_field=IntegerField(),
            )
        ),
        label="Membership plan",
        empty_label="Choose a membership plan",
        help_text="If no plans are listed, create a membership plan first.",
    )

    class Meta:
        model = Gym
        fields = [
            "name",
            "email",
            "phone",
            "age",
            "city",
            "membership",
            "joined_on",
            "is_active",
        ]
        widgets = {
            "joined_on": forms.DateInput(attrs={"type": "date"}),
        }


class MembershipForm(StyledModelForm):
    class Meta:
        model = Membership
        fields = [
            "mem_name",
            "description",
            "benefits",
            "price",
            "duration",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
            "benefits": forms.Textarea(
                attrs={
                    "rows": 6,
                    "placeholder": "Gym access\nWorkout equipment",
                }
            ),
            "duration": forms.Select(
                choices=[
                    (1, "1 Month"),
                    (3, "3 Months"),
                    (6, "6 Months"),
                    (12, "12 Months"),
                ]
            ),
        }
