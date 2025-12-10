from django.urls import path
from . import views

urlpatterns = [
    path('forecast/', views.ForecastAPIView.as_view(), name='forecast'),
    path('supplier_recommend/', views.SupplierRecommendAPIView.as_view(), name='supplier_recommend'),
    path('negotiation_sim/', views.NegotiationSimAPIView.as_view(), name='negotiation_sim'),
    path('suppliers/', views.SupplierListAPIView.as_view(), name='suppliers'),
    path('orders/', views.ProcurementOrderListAPIView.as_view(), name='orders'),
]
