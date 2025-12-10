from django.db import models

class Supplier(models.Model):
    supplier_id = models.CharField(max_length=64, unique=True)
    name = models.CharField(max_length=256)
    region = models.CharField(max_length=64, blank=True, null=True)
    reliability_score = models.FloatField(default=0.5)
    risk_score = models.FloatField(default=0.5)

    def __str__(self):
        return f"{self.name} ({self.supplier_id})"

class ProcurementOrder(models.Model):
    order_id = models.CharField(max_length=64, unique=True)
    category = models.CharField(max_length=128)
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True)
    order_date = models.DateField()
    quantity = models.FloatField()
    bid_price = models.FloatField()
    delivery_days = models.IntegerField()
    historical_saving = models.FloatField(default=0.0)

    class Meta:
        ordering = ['-order_date']

    def __str__(self):
        return f"Order {self.order_id} - {self.category} - {self.bid_price}"
