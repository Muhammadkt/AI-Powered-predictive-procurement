from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics
from .models import Supplier, ProcurementOrder
from .serializers import SupplierSerializer, ProcurementOrderSerializer
import joblib
import os
from django.conf import settings
import numpy as np
import pandas as pd

MODEL_DIR = getattr(settings, 'MODEL_DIR', os.path.join(os.path.dirname(__file__), '..', 'ds_models', 'models'))

class ForecastAPIView(APIView):
    def get(self, request, format=None):
        category = request.query_params.get('category', 'default')
        model_path = os.path.join(MODEL_DIR, f'prophet_{category}.pkl')
        if os.path.exists(model_path):
            m = joblib.load(model_path)
            future_df = m.make_future_dataframe(periods=30)
            forecast = m.predict(future_df)
            data = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(30).to_dict(orient='records')
            return Response({'category': category, 'forecast': data})
        recent = ProcurementOrder.objects.filter(category=category).order_by('-order_date')[:60]
        if recent:
            prices = [o.bid_price for o in recent]
            mean = float(np.mean(prices))
            dates = pd.date_range(end=pd.Timestamp.today(), periods=30).tolist()
            data = [{'ds': str(d.date()), 'yhat': mean, 'yhat_lower': mean*0.95, 'yhat_upper': mean*1.05} for d in dates]
            return Response({'category': category, 'forecast': data})
        return Response({'detail': 'model not found and no data'}, status=status.HTTP_404_NOT_FOUND)

class SupplierRecommendAPIView(APIView):
    def get(self, request):
        category = request.query_params.get('category')
        k = int(request.query_params.get('k', 5))
        qs = Supplier.objects.all()
        out = []
        for s in qs:
            score = float(s.reliability_score) - float(s.risk_score)
            out.append({'supplier_id': s.supplier_id, 'name': s.name, 'score': score, 'region': s.region})
        out = sorted(out, key=lambda x: -x['score'])[:k]
        return Response(out)

class NegotiationSimAPIView(APIView):
    def post(self, request):
        payload = request.data
        supplier_bid = float(payload.get('supplier_bid', 100.0))
        buyer_target = float(payload.get('buyer_target', 90.0))
        supplier_id = payload.get('supplier_id')
        supplier = None
        if supplier_id:
            try:
                supplier = Supplier.objects.get(supplier_id=supplier_id)
            except Supplier.DoesNotExist:
                supplier = None
        reliability = supplier.reliability_score if supplier else 0.5
        deal_price = buyer_target * (1 - 0.05 * reliability) + supplier_bid * (0.05 * reliability)
        return Response({'deal_price': deal_price, 'reliability': reliability})

class SupplierListAPIView(generics.ListAPIView):
    serializer_class = SupplierSerializer
    queryset = Supplier.objects.all()

class ProcurementOrderListAPIView(generics.ListCreateAPIView):
    serializer_class = ProcurementOrderSerializer
    queryset = ProcurementOrder.objects.all()
