from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("members/", views.MemberListView.as_view(), name="member_list"),
    path("members/add/", views.MemberCreateView.as_view(), name="member_add"),
    path("members/<int:pk>/edit/", views.MemberUpdateView.as_view(), name="member_edit"),
    path(
        "members/<int:pk>/delete/",
        views.MemberDeleteView.as_view(),
        name="member_delete",
    ),
    path("plans/", views.MembershipListView.as_view(), name="plan_list"),
    path("plans/add/", views.MembershipCreateView.as_view(), name="plan_add"),
    path("plans/<int:pk>/edit/", views.MembershipUpdateView.as_view(), name="plan_edit"),
    path("plans/<int:pk>/delete/", views.membership_delete, name="plan_delete"),
]
