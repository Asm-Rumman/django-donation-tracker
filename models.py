from django.db import models


class Donor(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.name


class Donation(models.Model):
    METHODS = [("cash", "Cash"), ("bank", "Bank transfer"), ("mobile", "Mobile banking")]

    donor = models.ForeignKey(Donor, on_delete=models.CASCADE, related_name="donations")
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    purpose = models.CharField(max_length=120, blank=True)
    method = models.CharField(max_length=10, choices=METHODS, default="cash")
    date = models.DateField()

    class Meta:
        ordering = ["-date"]

    def __str__(self):
        return f"{self.donor} - {self.amount}"
