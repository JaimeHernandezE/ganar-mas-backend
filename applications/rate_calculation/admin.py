from django.contrib import admin
from .models import RateCalculation, TaxConfig


@admin.register(RateCalculation)
class RateCalculationAdmin(admin.ModelAdmin):
    list_display = [
        'user', 'title', 'desired_monthly_income', 'hours_per_month',
        'hourly_rate_after_tax', 'country', 'created_at'
    ]
    list_filter = ['country', 'created_at']
    search_fields = ['user__username', 'title', 'notes']
    readonly_fields = [
        'hourly_rate_before_tax', 'hourly_rate_after_tax',
        'monthly_income_after_tax', 'tax_amount', 'profit_margin',
        'created_at', 'updated_at'
    ]
    fieldsets = (
        ('Información del Usuario', {
            'fields': ('user', 'country')
        }),
        ('Datos de Entrada', {
            'fields': (
                'desired_monthly_income', 'hours_per_month',
                'expenses_percentage'
            )
        }),
        ('Resultados Calculados', {
            'fields': (
                'hourly_rate_before_tax', 'hourly_rate_after_tax',
                'monthly_income_after_tax', 'tax_amount', 'profit_margin'
            ),
            'classes': ('collapse',)
        }),
        ('Metadatos', {
            'fields': ('title', 'notes', 'created_at', 'updated_at')
        }),
    )


@admin.register(TaxConfig)
class TaxConfigAdmin(admin.ModelAdmin):
    list_display = ['country', 'tax_rate', 'social_security_rate', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['country']
    readonly_fields = ['created_at', 'updated_at']
