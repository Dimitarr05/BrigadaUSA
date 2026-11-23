from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class BrigadaUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("BrigadaUSA", {"fields": ("display_name",)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("BrigadaUSA", {"fields": ("display_name",)}),
    )
    list_display = ("username", "email", "display_name", "is_staff")
