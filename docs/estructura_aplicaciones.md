# 📁 Estructura de Aplicaciones - Ganar Más

## 🎯 Principios de Organización

Este documento define los principios y estándares para la estructura de aplicaciones en el proyecto Ganar Más.

## 📊 Comparación: Estándar Django vs. Propuesta

### Estándar Oficial de Django (Simple)
```
app/
├── __init__.py
├── admin.py
├── apps.py
├── models.py      # Todos los modelos en un archivo
├── views.py        # Todas las vistas en un archivo
├── urls.py
├── tests.py
└── migrations/
```

**Ventajas:**
- ✅ Simple y directo
- ✅ Fácil de entender para principiantes
- ✅ Django lo reconoce automáticamente
- ✅ Adecuado para apps pequeñas

**Desventajas:**
- ❌ Archivos pueden volverse muy grandes
- ❌ Difícil de navegar en apps complejas
- ❌ Mezcla diferentes responsabilidades

### Estructura Propuesta (Para Proyectos Grandes)
```
app/
├── __init__.py
├── apps.py
├── admin.py
├── api/                    # API REST (DRF)
│   ├── __init__.py
│   ├── views/              # ViewSets
│   │   ├── __init__.py
│   │   └── user_views.py
│   ├── viewsets/           # ViewSets específicos
│   │   ├── __init__.py
│   │   └── user_viewset.py
│   └── serializers/        # DRF Serializers
│       ├── __init__.py
│       └── user_serializer.py
├── models/                 # Modelos de Django
│   ├── __init__.py
│   └── user.py
├── services/               # Lógica de negocio
│   ├── __init__.py
│   └── user_service.py
├── signals/                # Django Signals
│   ├── __init__.py
│   └── user_signals.py
├── management/             # Comandos personalizados
│   └── commands/
│       └── create_users.py
├── utils/                  # Utilidades específicas de la app
│   ├── __init__.py
│   └── helpers.py
├── urls.py                 # URLs de la app
├── tests/                  # Tests
│   ├── __init__.py
│   ├── test_models.py
│   └── test_views.py
└── migrations/
```

**Ventajas:**
- ✅ Código más organizado y escalable
- ✅ Separación clara de responsabilidades
- ✅ Fácil de navegar en apps grandes
- ✅ Facilita trabajo en equipo
- ✅ Mejor para proyectos enterprise

**Desventajas:**
- ❌ Más complejo inicialmente
- ❌ Requiere más archivos `__init__.py`
- ❌ Puede ser excesivo para apps simples

## 🏗️ Estructura Propuesta para Ganar Más

### Principios

1. **Separación por Responsabilidad**: Cada tipo de componente en su carpeta
2. **Escalabilidad**: Fácil agregar nuevos componentes sin desorden
3. **Claridad**: Cualquier desarrollador puede encontrar código rápidamente
4. **Mantenibilidad**: Cambios aislados por funcionalidad

### Estructura Detallada

#### 📦 Carpeta `api/`
Contiene todo lo relacionado con la API REST (Django REST Framework).

```
api/
├── __init__.py           # Exporta viewsets y serializers principales
├── viewsets/             # ViewSets de DRF
│   ├── __init__.py
│   ├── user_viewset.py
│   └── calculation_viewset.py
├── views/                # Views genéricas (si se necesitan)
│   ├── __init__.py
│   └── custom_views.py
└── serializers/          # Serializers de DRF
    ├── __init__.py
    ├── user_serializer.py
    └── calculation_serializer.py
```

**Cuándo usar:**
- App expone API REST
- Múltiples ViewSets o Serializers
- Necesitas separar lógica de API

**Ejemplo de `api/__init__.py`:**
```python
from .viewsets import UserProfileViewSet, RateCalculationViewSet
from .serializers import UserSerializer, RateCalculationSerializer

__all__ = [
    'UserProfileViewSet',
    'RateCalculationViewSet',
    'UserSerializer',
    'RateCalculationSerializer',
]
```

#### 📊 Carpeta `models/`
Modelos de Django organizados por dominio.

```
models/
├── __init__.py           # Exporta todos los modelos
├── user.py               # UserProfile
└── calculation.py       # RateCalculation, TaxConfig
```

**Cuándo usar:**
- Múltiples modelos en la app
- Modelos relacionados pero distintos
- Necesitas mejor organización

**Ejemplo de `models/__init__.py`:**
```python
from .user import UserProfile
from .calculation import RateCalculation, TaxConfig

__all__ = ['UserProfile', 'RateCalculation', 'TaxConfig']
```

#### ⚙️ Carpeta `services/`
Lógica de negocio que no pertenece a modelos ni vistas.

```
services/
├── __init__.py
├── user_service.py       # Lógica de usuarios
└── calculation_service.py  # Lógica de cálculos
```

**Cuándo usar:**
- Lógica de negocio compleja
- Operaciones que involucran múltiples modelos
- Cálculos o transformaciones de datos
- Integración con servicios externos

**Ejemplo:**
```python
# services/calculation_service.py
from decimal import Decimal
from ..models import RateCalculation, TaxConfig

class CalculationService:
    @staticmethod
    def calculate_hourly_rate(calculation):
        """Calcula la tarifa horaria considerando impuestos y gastos"""
        try:
            tax_config = TaxConfig.objects.get(
                country=calculation.country,
                is_active=True
            )
            tax_rate = tax_config.tax_rate
            social_security_rate = tax_config.social_security_rate
        except TaxConfig.DoesNotExist:
            tax_rate = Decimal('19.00')
            social_security_rate = Decimal('0')

        expenses_factor = Decimal('1') + (calculation.expenses_percentage / Decimal('100'))
        desired_with_expenses = calculation.desired_monthly_income * expenses_factor
        
        hourly_rate_before_tax = desired_with_expenses / calculation.hours_per_month
        
        total_tax_rate = tax_rate + social_security_rate
        tax_amount = (calculation.desired_monthly_income * total_tax_rate) / Decimal('100')
        
        monthly_after_tax = calculation.desired_monthly_income - tax_amount
        hourly_rate_after_tax = monthly_after_tax / calculation.hours_per_month
        
        if hourly_rate_before_tax > 0:
            profit_margin = ((hourly_rate_after_tax - hourly_rate_before_tax) / hourly_rate_before_tax) * Decimal('100')
        else:
            profit_margin = Decimal('0')

        return {
            'hourly_rate_before_tax': hourly_rate_before_tax,
            'hourly_rate_after_tax': hourly_rate_after_tax,
            'monthly_income_after_tax': monthly_after_tax,
            'tax_amount': tax_amount,
            'profit_margin': profit_margin
        }
```

#### 🔔 Carpeta `signals/`
Django Signals para eventos del modelo.

```
signals/
├── __init__.py           # Registra todos los signals
└── user_signals.py       # Signals relacionados con usuarios
```

**Cuándo usar:**
- Necesitas reaccionar a eventos de modelos
- post_save, pre_delete, etc.
- Evita poner signals en models.py

**Ejemplo:**
```python
# signals/user_signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from ..models import UserProfile

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Crea automáticamente un perfil cuando se crea un usuario"""
    if created:
        UserProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """Guarda el perfil cuando se guarda el usuario"""
    if hasattr(instance, 'profile'):
        instance.profile.save()
```

**Ejemplo de `signals/__init__.py`:**
```python
# Importa todos los signals para que se registren
from . import user_signals

__all__ = ['user_signals']
```

#### 🛠️ Carpeta `management/`
Comandos personalizados de Django.

```
management/
└── commands/
    ├── __init__.py
    └── populate_tax_configs.py
```

**Cuándo usar:**
- Comandos personalizados de gestión
- Scripts de migración de datos
- Tareas administrativas

**Ejemplo:**
```python
# management/commands/populate_tax_configs.py
from django.core.management.base import BaseCommand
from applications.rate_calculation.models import TaxConfig

class Command(BaseCommand):
    help = 'Pobla la base de datos con configuraciones de impuestos por defecto'

    def handle(self, *args, **options):
        countries = [
            {'country': 'Chile', 'tax_rate': 19.00, 'social_security_rate': 0},
            {'country': 'Argentina', 'tax_rate': 21.00, 'social_security_rate': 0},
            {'country': 'México', 'tax_rate': 16.00, 'social_security_rate': 0},
        ]
        
        for country_data in countries:
            TaxConfig.objects.get_or_create(
                country=country_data['country'],
                defaults={
                    'tax_rate': country_data['tax_rate'],
                    'social_security_rate': country_data['social_security_rate']
                }
            )
        
        self.stdout.write(self.style.SUCCESS('Configuraciones de impuestos creadas exitosamente'))
```

#### 🔧 Carpeta `utils/`
Utilidades específicas de la app.

```
utils/
├── __init__.py
└── helpers.py            # Funciones auxiliares
```

**Cuándo usar:**
- Funciones helper específicas de la app
- Validadores personalizados
- Formatters, parsers, etc.

**Ejemplo:**
```python
# utils/helpers.py
from decimal import Decimal

def format_currency(amount, currency='CLP'):
    """Formatea un monto según la moneda"""
    if currency == 'CLP':
        return f"${amount:,.0f}".replace(',', '.')
    elif currency == 'USD':
        return f"${amount:,.2f}"
    return str(amount)

def validate_hours_per_month(hours):
    """Valida que las horas por mes sean razonables"""
    if hours < 1:
        raise ValueError("Las horas deben ser al menos 1")
    if hours > 744:  # Máximo horas en un mes
        raise ValueError("Las horas no pueden exceder 744 por mes")
    return Decimal(str(hours))
```

#### 🧪 Carpeta `tests/`
Tests organizados por tipo.

```
tests/
├── __init__.py
├── test_models.py
├── test_views.py
├── test_services.py
└── test_serializers.py
```

**Ejemplo:**
```python
# tests/test_services.py
from django.test import TestCase
from applications.rate_calculation.models import RateCalculation
from applications.rate_calculation.services import CalculationService
from django.contrib.auth.models import User

class CalculationServiceTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='test', password='test')
        self.calculation = RateCalculation.objects.create(
            user=self.user,
            desired_monthly_income=1000000,
            hours_per_month=160,
            expenses_percentage=10,
            country='Chile'
        )

    def test_calculate_hourly_rate(self):
        result = CalculationService.calculate_hourly_rate(self.calculation)
        self.assertIsNotNone(result['hourly_rate_after_tax'])
        self.assertGreater(result['hourly_rate_after_tax'], 0)
```

## 📝 Reglas de Implementación

### 1. Archivos `__init__.py`
Cada carpeta debe tener `__init__.py` que exporte los elementos principales:

```python
# models/__init__.py
from .user import UserProfile
from .calculation import RateCalculation, TaxConfig

__all__ = ['UserProfile', 'RateCalculation', 'TaxConfig']
```

```python
# api/viewsets/__init__.py
from .user_viewset import UserProfileViewSet
from .calculation_viewset import RateCalculationViewSet

__all__ = ['UserProfileViewSet', 'RateCalculationViewSet']
```

### 2. Imports
Usar imports relativos dentro de la app:

```python
# ✅ Correcto
from .models import UserProfile
from .services import UserService
from ..user.models import UserProfile  # Si necesitas importar de otra app

# ❌ Evitar
from applications.user.models import UserProfile
```

### 3. Cuándo NO usar esta estructura
- Apps muy simples (1-2 modelos, pocas vistas)
- Prototipos rápidos
- Apps de solo lectura (solo modelos)

## 🎯 Aplicación a Nuestras Apps

### `applications/user/`
```
user/
├── __init__.py
├── apps.py
├── admin.py
├── api/
│   ├── __init__.py
│   ├── viewsets/
│   │   ├── __init__.py
│   │   └── user_profile_viewset.py
│   └── serializers/
│       ├── __init__.py
│       ├── user_serializer.py
│       └── user_profile_serializer.py
├── models/
│   ├── __init__.py
│   └── user_profile.py
├── services/
│   ├── __init__.py
│   └── user_service.py
├── signals/
│   ├── __init__.py
│   └── user_signals.py
├── urls.py
└── tests/
    ├── __init__.py
    ├── test_models.py
    └── test_views.py
```

### `applications/rate_calculation/`
```
rate_calculation/
├── __init__.py
├── apps.py
├── admin.py
├── api/
│   ├── __init__.py
│   ├── viewsets/
│   │   ├── __init__.py
│   │   ├── rate_calculation_viewset.py
│   │   └── tax_config_viewset.py
│   └── serializers/
│       ├── __init__.py
│       ├── rate_calculation_serializer.py
│       ├── tax_config_serializer.py
│       └── summary_serializer.py
├── models/
│   ├── __init__.py
│   ├── rate_calculation.py
│   └── tax_config.py
├── services/
│   ├── __init__.py
│   └── calculation_service.py  # Lógica de cálculos
├── management/
│   └── commands/
│       ├── __init__.py
│       └── populate_tax_configs.py
├── urls.py
└── tests/
    ├── __init__.py
    ├── test_models.py
    ├── test_views.py
    └── test_services.py
```

## 📚 Referencias

- [Django Best Practices - Two Scoops of Django](https://www.feldroy.com/books/two-scoops-of-django-3-x)
- [Django Project Structure](https://docs.djangoproject.com/en/stable/intro/reusable-apps/)
- [Django REST Framework Organization](https://www.django-rest-framework.org/)
- [Django Signals Documentation](https://docs.djangoproject.com/en/stable/topics/signals/)
- [Django Management Commands](https://docs.djangoproject.com/en/stable/howto/custom-management-commands/)

## ✅ Checklist de Migración

Antes de aplicar esta estructura a una app:

- [ ] La app tiene más de 3 modelos o 5 vistas
- [ ] El código se está volviendo difícil de navegar
- [ ] Múltiples desarrolladores trabajan en la app
- [ ] Hay lógica de negocio compleja que necesita separarse
- [ ] Se planea escalar la funcionalidad

## 🚀 Próximos Pasos

1. ✅ Documentar estructura propuesta (este documento)
2. ⏳ Revisar y aprobar estructura
3. ⏳ Crear estructura de carpetas según este documento
4. ⏳ Mover código existente a nuevas ubicaciones
5. ⏳ Actualizar imports en toda la aplicación
6. ⏳ Actualizar tests para reflejar nueva estructura
7. ⏳ Documentar cambios en CHANGELOG

## 📌 Notas Importantes

- Esta estructura es **opcional** y debe aplicarse gradualmente
- No es necesario reestructurar apps simples que funcionan bien
- La prioridad es mantener el código funcionando
- Se puede migrar app por app según necesidad

