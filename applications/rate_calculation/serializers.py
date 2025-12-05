from rest_framework import serializers
from decimal import Decimal
from .models import RateCalculation, TaxConfig


class TaxConfigSerializer(serializers.ModelSerializer):
    """Serializer para TaxConfig"""
    class Meta:
        model = TaxConfig
        fields = [
            'id', 'country', 'tax_rate', 'social_security_rate',
            'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class RateCalculationSerializer(serializers.ModelSerializer):
    """Serializer para RateCalculation"""
    user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = RateCalculation
        fields = [
            'id', 'user', 'desired_monthly_income', 'hours_per_month',
            'expenses_percentage', 'country', 'hourly_rate_before_tax',
            'hourly_rate_after_tax', 'monthly_income_after_tax', 'tax_amount',
            'profit_margin', 'title', 'notes', 'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'user', 'hourly_rate_before_tax', 'hourly_rate_after_tax',
            'monthly_income_after_tax', 'tax_amount', 'profit_margin',
            'created_at', 'updated_at'
        ]

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class RateCalculationSummarySerializer(serializers.Serializer):
    """Serializer para resumen estadístico de cálculos"""
    total_calculations = serializers.IntegerField()
    average_hourly_rate = serializers.DecimalField(max_digits=12, decimal_places=2)
    average_monthly_income = serializers.DecimalField(max_digits=12, decimal_places=2)
    total_tax_paid = serializers.DecimalField(max_digits=12, decimal_places=2)
