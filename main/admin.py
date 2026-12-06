from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Hall, Booking


@admin.register(Hall)
class HallAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "category",
    )
    list_display_links = ("name",)
    list_filter = ("category",)
    ordering = ('name',)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (  # pyright: ignore
        ("Дополнительные данные", {"fields": ("full_name", "phone")}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Дополнительные данные", {"fields": ("full_name", "phone")}),
    )


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "hall", "date", "status")
    list_filter = ("status", "payment_method")
    search_fields = ("user__username", "hall__name")
    list_editable = ("status",)
    ordering = ("-id",)
