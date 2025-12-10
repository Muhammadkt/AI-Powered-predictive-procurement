from rest_framework import serializers
from .models import Supplier, ProcurementOrder

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = '__all__'

class ProcurementOrderSerializer(serializers.ModelSerializer):
    supplier = SupplierSerializer()
    class Meta:
        model = ProcurementOrder
        fields = '__all__'
