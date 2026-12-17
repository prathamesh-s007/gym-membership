from django.contrib import admin

from .models import Gym, Membership


@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):
    list_display = ("mem_name", "package_key", "price", "duration", "is_predefined")
    list_filter = ("is_predefined", "package_key", "duration")
    search_fields = ("mem_name", "description")


@admin.register(Gym)
class GymAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "membership", "joined_on", "is_active")
    list_filter = ("is_active", "membership", "joined_on")
    search_fields = ("name", "email", "city")
