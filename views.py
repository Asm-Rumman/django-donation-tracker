import csv

from django.db.models import Count, Sum
from django.db.models.functions import TruncMonth
from django.http import HttpResponse
from django.shortcuts import render

from .models import Donation


def report(request):
    """Totals per donor and per month, plus the grand total."""
    by_donor = (
        Donation.objects.values("donor__name")
        .annotate(total=Sum("amount"), count=Count("id"))
        .order_by("-total")
    )
    by_month = (
        Donation.objects.annotate(month=TruncMonth("date"))
        .values("month")
        .annotate(total=Sum("amount"))
        .order_by("month")
    )
    grand_total = Donation.objects.aggregate(total=Sum("amount"))["total"] or 0
    return render(request, "donations/report.html", {"by_donor": by_donor, "by_month": by_month, "grand_total": grand_total})


def export_csv(request):
    """Download all donations as a CSV file."""
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="donations.csv"'
    writer = csv.writer(response)
    writer.writerow(["date", "donor", "amount", "purpose", "method"])
    for d in Donation.objects.select_related("donor"):
        writer.writerow([d.date, d.donor.name, d.amount, d.purpose, d.method])
    return response
