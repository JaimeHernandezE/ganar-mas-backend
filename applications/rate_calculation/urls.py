from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TaxConfigViewSet,
    RateCalculationViewSet
)

router = DefaultRouter()
router.register(r'tax-configs', TaxConfigViewSet, basename='tax-config')
router.register(r'calculations', RateCalculationViewSet, basename='calculation')

urlpatterns = [
    path('', include(router.urls)),
]
