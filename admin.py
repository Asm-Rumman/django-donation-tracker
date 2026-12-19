from django.contrib import admin

from .models import Donation, Donor


@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = ("name", "email")
    search_fields = ("name", "email")


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ("date", "donor", "amount", "purpose", "method")
    list_filter = ("method", "date")
