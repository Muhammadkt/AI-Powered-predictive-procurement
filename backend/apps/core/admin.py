from django.contrib import admin
from .models import Supplier, ProcurementOrder

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('supplier_id','name','region','reliability_score','risk_score')

@admin.register(ProcurementOrder)
class ProcurementOrderAdmin(admin.ModelAdmin):
    list_display = ('order_id','category','supplier','order_date','bid_price')
    list_filter = ('category','order_date')
