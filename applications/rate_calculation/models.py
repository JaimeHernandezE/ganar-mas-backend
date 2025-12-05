from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal


class TaxConfig(models.Model):
    """Configuración de impuestos por país"""
    country = models.CharField(max_length=100, unique=True)
    tax_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0'))],
        help_text="Tasa de impuesto en porcentaje (ej: 19.00 para 19%)"
    )
    social_security_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=Decimal('0'),
        validators=[MinValueValidator(Decimal('0'))],
        help_text="Tasa de seguridad social en porcentaje"
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.country} - {self.tax_rate}%"

    class Meta:
        verbose_name = "Configuración de Impuestos"
        verbose_name_plural = "Configuraciones de Impuestos"


class RateCalculation(models.Model):
    """Cálculo de tarifas de freelancer"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='calculations')
    
    # Datos de entrada
    desired_monthly_income = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0'))],
        help_text="Ingreso mensual deseado"
    )
    hours_per_month = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        help_text="Horas trabajadas por mes"
    )
    expenses_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=Decimal('0'),
        validators=[MinValueValidator(Decimal('0'))],
        help_text="Porcentaje de gastos operacionales"
    )
    country = models.CharField(max_length=100, default='Chile')
    
    # Resultados calculados
    hourly_rate_before_tax = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )
    hourly_rate_after_tax = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )
    monthly_income_after_tax = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )
    tax_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )
    profit_margin = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Margen de ganancia en porcentaje"
    )
    
    # Metadatos
    title = models.CharField(max_length=200, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.title or 'Sin título'} - {self.created_at.strftime('%Y-%m-%d')}"

    class Meta:
        verbose_name = "Cálculo de Tarifa"
        verbose_name_plural = "Cálculos de Tarifas"
        ordering = ['-created_at']
