# 💰 Ganar Más - Backend API

Backend Django REST Framework para la plataforma Ganar Más, que ayuda a freelancers y profesionales independientes a calcular tarifas considerando impuestos y rentabilidad.

## 📋 Stack Tecnológico

- **Framework**: Django 5.0 + Django REST Framework
- **Base de Datos**: PostgreSQL 15
- **Autenticación**: JWT (Simple JWT)
- **Containerization**: Docker + Docker Compose
- **CORS**: django-cors-headers

## 🏗️ Estructura del Proyecto

```
ganar-mas-backend/
├── ganar_mas/              # Configuración Django
│   ├── settings/          # Settings separados por entorno
│   │   ├── base.py        # Settings comunes
│   │   ├── local.py       # Settings para desarrollo (Docker)
│   │   └── production.py  # Settings para producción
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── applications/          # Aplicaciones del proyecto
│   ├── user/             # App de usuarios
│   │   ├── models.py     # UserProfile
│   │   ├── serializers.py # UserSerializer, UserProfileSerializer, RegisterSerializer
│   │   ├── views.py      # UserProfileViewSet, RegisterViewSet
│   │   ├── urls.py       # URLs de usuarios
│   │   └── admin.py      # Django Admin
│   └── rate_calculation/ # App principal de cálculos
│       ├── models.py     # RateCalculation, TaxConfig
│       ├── serializers.py # RateCalculationSerializer, TaxConfigSerializer
│       ├── views.py      # RateCalculationViewSet, TaxConfigViewSet
│       ├── urls.py       # URLs de cálculos
│       └── admin.py      # Django Admin
├── Dockerfile
├── docker-compose.yml
├── entrypoint.sh
├── requirements.txt
└── manage.py
```

## 🚀 Quick Start con Docker

### Prerrequisitos

- Docker Desktop instalado
- Git

### Paso 1: Configurar Variables de Entorno

```bash
# Copiar el archivo de ejemplo (si existe)
cp .env.example .env

# O crear .env manualmente con:
SECRET_KEY=tu-secret-key-aqui
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=ganar_mas_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=db
DB_PORT=5432
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### Paso 2: Levantar los Servicios

```bash
# Construir e iniciar todos los contenedores
docker-compose up --build

# O en modo detached (background)
docker-compose up -d --build
```

**Primera vez toma ~3-5 minutos**:
- Descarga imágenes de Docker
- Instala dependencias Python
- Ejecuta migraciones
- Crea superusuario automáticamente (admin/admin123)

### Paso 3: Acceder a la API

Una vez que todo esté corriendo:

- **API**: http://localhost:8000/api/
- **Django Admin**: http://localhost:8000/admin/
  - Usuario: `admin`
  - Contraseña: `admin123`

## 📝 Endpoints API Principales

### Autenticación
- `POST /api/auth/register/` - Registro de usuario
- `POST /api/auth/login/` - Login (obtiene JWT)
- `POST /api/auth/refresh/` - Refresh token

### Perfil
- `GET /api/profile/me/` - Ver perfil actual
- `PATCH /api/profile/me/` - Actualizar perfil

### Cálculos
- `GET /api/calculations/` - Listar cálculos del usuario
- `POST /api/calculations/` - Crear nuevo cálculo
- `GET /api/calculations/{id}/` - Detalle de cálculo
- `PUT /api/calculations/{id}/` - Actualizar cálculo
- `DELETE /api/calculations/{id}/` - Eliminar cálculo
- `POST /api/calculations/{id}/recalculate/` - Recalcular
- `GET /api/calculations/summary/` - Resumen estadístico

### Configuraciones
- `GET /api/tax-configs/` - Listar configuraciones de impuestos
- `GET /api/tax-configs/by_country/?country=Chile` - Por país

## 🎯 Comandos Útiles

### Ver logs
```bash
docker-compose logs -f backend
```

### Detener servicios
```bash
docker-compose down
```

### Ejecutar migraciones manualmente
```bash
docker-compose exec backend python manage.py migrate
```

### Crear superusuario
```bash
docker-compose exec backend python manage.py createsuperuser
```

### Django shell
```bash
docker-compose exec backend python manage.py shell
```

## 🗄️ Modelos

### Aplicación `user`
- **UserProfile**: Perfil extendido del usuario con información profesional

### Aplicación `rate_calculation`
- **RateCalculation**: Cálculo de tarifas que incluye:
  - Ingreso mensual deseado
  - Horas trabajadas por mes
  - Porcentaje de gastos
  - Cálculos automáticos de tarifas antes/después de impuestos
- **TaxConfig**: Configuraciones de impuestos por país

## 🔧 Desarrollo Local

Los cambios se reflejan automáticamente gracias al hot reload de Django.

## 🧪 Testing

```bash
docker-compose exec backend python manage.py test
```

## 📄 Licencia

MIT License

