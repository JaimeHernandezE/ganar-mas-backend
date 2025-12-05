from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.db.models import Avg, Sum, Count
from decimal import Decimal
from .models import RateCalculation, TaxConfig
from .serializers import (
    TaxConfigSerializer,
    RateCalculationSerializer,
    RateCalculationSummarySerializer
)


class TaxConfigViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet para configuraciones de impuestos (solo lectura)"""
    queryset = TaxConfig.objects.filter(is_active=True)
    serializer_class = TaxConfigSerializer
    permission_classes = [AllowAny]

    @action(detail=False, methods=['get'])
    def by_country(self, request):
        """Obtener configuración de impuestos por país"""
        country = request.query_params.get('country', 'Chile')
        try:
            tax_config = TaxConfig.objects.get(country=country, is_active=True)
            serializer = self.get_serializer(tax_config)
            return Response(serializer.data)
        except TaxConfig.DoesNotExist:
            # Retornar configuración por defecto
            default_config = {
                'country': country,
                'tax_rate': Decimal('19.00'),
                'social_security_rate': Decimal('0'),
                'is_active': True
            }
            return Response(default_config)


class RateCalculationViewSet(viewsets.ModelViewSet):
    """ViewSet para cálculos de tarifas"""
    serializer_class = RateCalculationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return RateCalculation.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        calculation = serializer.save()
        self._calculate_rates(calculation)

    def perform_update(self, serializer):
        calculation = serializer.save()
        self._calculate_rates(calculation)

    def _calculate_rates(self, calculation):
        """Calcular tarifas basado en los datos del cálculo"""
        try:
            # Obtener configuración de impuestos
            try:
                tax_config = TaxConfig.objects.get(
                    country=calculation.country,
                    is_active=True
                )
                tax_rate = tax_config.tax_rate
                social_security_rate = tax_config.social_security_rate
            except TaxConfig.DoesNotExist:
                # Valores por defecto
                tax_rate = Decimal('19.00')
                social_security_rate = Decimal('0')

            # Calcular tarifa horaria antes de impuestos
            # Considerando gastos operacionales
            expenses_factor = Decimal('1') + (calculation.expenses_percentage / Decimal('100'))
            desired_with_expenses = calculation.desired_monthly_income * expenses_factor
            
            hourly_rate_before_tax = desired_with_expenses / calculation.hours_per_month
            
            # Calcular impuestos totales
            total_tax_rate = tax_rate + social_security_rate
            tax_amount = (calculation.desired_monthly_income * total_tax_rate) / Decimal('100')
            
            # Calcular tarifa horaria después de impuestos
            monthly_after_tax = calculation.desired_monthly_income - tax_amount
            hourly_rate_after_tax = monthly_after_tax / calculation.hours_per_month
            
            # Calcular margen de ganancia
            if hourly_rate_before_tax > 0:
                profit_margin = ((hourly_rate_after_tax - hourly_rate_before_tax) / hourly_rate_before_tax) * Decimal('100')
            else:
                profit_margin = Decimal('0')

            # Actualizar el cálculo
            calculation.hourly_rate_before_tax = hourly_rate_before_tax
            calculation.hourly_rate_after_tax = hourly_rate_after_tax
            calculation.monthly_income_after_tax = monthly_after_tax
            calculation.tax_amount = tax_amount
            calculation.profit_margin = profit_margin
            calculation.save()

        except Exception as e:
            # En caso de error, dejar los campos en None
            pass

    @action(detail=True, methods=['post'])
    def recalculate(self, request, pk=None):
        """Recalcular un cálculo existente"""
        calculation = self.get_object()
        self._calculate_rates(calculation)
        serializer = self.get_serializer(calculation)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Obtener resumen estadístico de los cálculos del usuario"""
        calculations = self.get_queryset()
        
        if not calculations.exists():
            return Response({
                'total_calculations': 0,
                'average_hourly_rate': 0,
                'average_monthly_income': 0,
                'total_tax_paid': 0
            })

        summary = calculations.aggregate(
            total_calculations=Count('id'),
            average_hourly_rate=Avg('hourly_rate_after_tax'),
            average_monthly_income=Avg('monthly_income_after_tax'),
            total_tax_paid=Sum('tax_amount')
        )

        serializer = RateCalculationSummarySerializer(summary)
        return Response(serializer.data)
