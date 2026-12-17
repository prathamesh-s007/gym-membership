from django.contrib import messages
from django.db.models import ProtectedError, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import GymForm, MembershipForm
from .models import Gym, Membership


def dashboard(request):
    context = {
        "member_count": Gym.objects.count(),
        "active_count": Gym.objects.filter(is_active=True).count(),
        "plan_count": Membership.objects.count(),
        "recent_members": Gym.objects.select_related("membership")[:5],
    }
    return render(request, "gyms/dashboard.html", context)


class MemberListView(ListView):
    model = Gym
    template_name = "gyms/member_list.html"
    context_object_name = "members"
    paginate_by = 10

    def get_queryset(self):
        queryset = Gym.objects.select_related("membership")
        query = self.request.GET.get("q", "").strip()
        status = self.request.GET.get("status", "")

        if query:
            queryset = queryset.filter(
                Q(name__icontains=query)
                | Q(email__icontains=query)
                | Q(city__icontains=query)
                | Q(membership__mem_name__icontains=query)
            )
        if status == "active":
            queryset = queryset.filter(is_active=True)
        elif status == "inactive":
            queryset = queryset.filter(is_active=False)
        return queryset


class MemberCreateView(CreateView):
    model = Gym
    form_class = GymForm
    template_name = "gyms/member_form.html"
    success_url = reverse_lazy("member_list")

    def get_initial(self):
        initial = super().get_initial()
        membership_id = self.request.GET.get("membership")
        if membership_id:
            initial["membership"] = membership_id
        return initial

    def form_valid(self, form):
        messages.success(self.request, "Member added successfully.")
        return super().form_valid(form)


class MemberUpdateView(UpdateView):
    model = Gym
    form_class = GymForm
    template_name = "gyms/member_form.html"
    success_url = reverse_lazy("member_list")

    def form_valid(self, form):
        messages.success(self.request, "Member details updated.")
        return super().form_valid(form)


class MemberDeleteView(DeleteView):
    model = Gym
    template_name = "gyms/member_confirm_delete.html"
    context_object_name = "member"
    success_url = reverse_lazy("member_list")

    def form_valid(self, form):
        messages.success(self.request, "Member removed.")
        return super().form_valid(form)


class MembershipListView(ListView):
    model = Membership
    template_name = "gyms/plan_list.html"
    context_object_name = "plans"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        predefined = {
            "basic": {
                "name": "Basic Package",
                "key": "basic",
                "description": "Essential gym access for a consistent fitness routine.",
                "benefits": [
                    "Gym access",
                    "Basic workout equipment",
                    "General workout guidance",
                    "Standard membership benefits",
                ],
                "plans": [],
            },
            "standard": {
                "name": "Standard Package",
                "key": "standard",
                "description": "Balanced support for regular training and progress.",
                "benefits": [
                    "Full gym access",
                    "Workout equipment",
                    "Personal workout guidance",
                    "Fitness progress tracking",
                ],
                "plans": [],
            },
            "premium": {
                "name": "Premium Package",
                "key": "premium",
                "description": "Expert support and a plan built around your goals.",
                "benefits": [
                    "Full gym access",
                    "Personal trainer assistance",
                    "Customized workout plan",
                    "Fitness progress tracking",
                    "Diet guidance",
                ],
                "plans": [],
            },
            "elite": {
                "name": "Elite Package",
                "key": "elite",
                "description": "The complete premium training experience.",
                "benefits": [
                    "Full gym access",
                    "Dedicated personal trainer",
                    "Customized workout and diet plans",
                    "Priority training sessions",
                    "Body composition tracking",
                    "Premium member benefits",
                ],
                "plans": [],
            },
        }
        custom_plans = []
        for plan in context["plans"]:
            if plan.is_predefined and plan.package_key in predefined:
                package = predefined[plan.package_key]
                if plan.description:
                    package["description"] = plan.description
                if plan.benefits:
                    package["benefits"] = [
                        benefit.strip()
                        for benefit in plan.benefits.splitlines()
                        if benefit.strip()
                    ]
                package["plans"].append(plan)
            else:
                custom_plans.append(plan)
        for package in predefined.values():
            package["plans"].sort(key=lambda plan: plan.duration)
        context["predefined_packages"] = list(predefined.values())
        context["custom_plans"] = custom_plans
        return context


class MembershipCreateView(CreateView):
    model = Membership
    form_class = MembershipForm
    template_name = "gyms/plan_form.html"
    success_url = reverse_lazy("plan_list")

    def form_valid(self, form):
        messages.success(self.request, "Membership plan created.")
        return super().form_valid(form)


class MembershipUpdateView(UpdateView):
    model = Membership
    form_class = MembershipForm
    template_name = "gyms/plan_form.html"
    success_url = reverse_lazy("plan_list")

    def form_valid(self, form):
        messages.success(self.request, "Membership plan updated.")
        return super().form_valid(form)


def membership_delete(request, pk):
    plan = get_object_or_404(Membership, pk=pk)
    if request.method == "POST":
        try:
            plan.delete()
        except ProtectedError:
            messages.error(
                request,
                "This plan is assigned to members. Move those members to another plan first.",
            )
        else:
            messages.success(request, "Membership plan deleted.")
        return redirect("plan_list")
    return render(request, "gyms/plan_confirm_delete.html", {"plan": plan})
