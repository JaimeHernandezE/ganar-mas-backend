# 🚀 Tarifas Inteligentes - Full Stack Application

Plataforma web para calcular tarifas de freelancers y profesionales independientes, con análisis de rentabilidad e impuestos.

## 📋 Stack Tecnológico

- **Backend**: Django 5.0 + Django REST Framework
- **Frontend**: React 18 + Next.js 14
- **Database**: PostgreSQL 15
- **Containerization**: Docker + Docker Compose
- **Styling**: Tailwind CSS
- **Authentication**: JWT (Simple JWT)

---

## 🏗️ Estructura del Proyecto

```
tarifas-inteligentes/
├── backend/                    # Django API
│   ├── api/                   # App principal
│   │   ├── models.py         # UserProfile, RateCalculation, TaxConfig
│   │   ├── serializers.py    # DRF Serializers
│   │   ├── views.py          # ViewSets y endpoints
│   │   └── admin.py          # Django Admin
│   ├── tarifas_inteligentes/ # Settings Django
│   ├── Dockerfile
│   ├── entrypoint.sh
│   └── requirements.txt
│
├── frontend/                   # React App
│   ├── src/
│   │   ├── pages/            # Next.js pages
│   │   ├── components/       # React components
│   │   └── styles/           # CSS global
│   ├── Dockerfile
│   └── package.json
│
├── docker-compose.yml         # Orquestación de servicios
├── .env                       # Variables de entorno (crear desde .env.example)
└── README.md
```

---

## 🚀 Quick Start con Docker

### Prerrequisitos

- Docker Desktop instalado ([Download](https://www.docker.com/products/docker-desktop/))
- Git

### Paso 1: Clonar el Repositorio

```bash
# Crear carpeta del proyecto
mkdir tarifas-inteligentes
cd tarifas-inteligentes

# Si ya tienes el código en GitHub
git clone https://github.com/TU-USUARIO/tarifas-inteligentes.git .

# O inicializar nuevo repositorio
git init
```

### Paso 2: Configurar Variables de Entorno

```bash
# Copiar el archivo de ejemplo
cp .env.example .env

# Editar con tus valores (opcional, los defaults funcionan)
nano .env  # o usar tu editor favorito
```

### Paso 3: Levantar los Servicios

```bash
# Construir e iniciar todos los contenedores
docker-compose up --build

# O en modo detached (background)
docker-compose up -d --build
```

**Primera vez toma ~5 minutos**:
- Descarga imágenes de Docker
- Instala dependencias Python
- Instala dependencias Node
- Ejecuta migraciones
- Crea superusuario automáticamente

### Paso 4: Acceder a la Aplicación

Una vez que todo esté corriendo:

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000/api/
- **Django Admin**: http://localhost:8000/admin/
  - Usuario: `admin`
  - Contraseña: `admin123`

---

## 🎯 Comandos Útiles de Docker

### Ver logs en tiempo real
```bash
# Todos los servicios
docker-compose logs -f

# Solo backend
docker-compose logs -f backend

# Solo frontend
docker-compose logs -f frontend
```

### Detener los servicios
```bash
docker-compose down

# Detener y eliminar volúmenes (borra la base de datos)
docker-compose down -v
```

### Reiniciar un servicio específico
```bash
docker-compose restart backend
docker-compose restart frontend
```

### Ejecutar comandos dentro de los contenedores
```bash
# Django migrations
docker-compose exec backend python manage.py migrate

# Crear superusuario manualmente
docker-compose exec backend python manage.py createsuperuser

# Django shell
docker-compose exec backend python manage.py shell

# Instalar nuevas dependencias Node
docker-compose exec frontend npm install nombre-paquete

# Acceder al shell del contenedor
docker-compose exec backend bash
docker-compose exec frontend sh
```

### Ver contenedores corriendo
```bash
docker-compose ps
```

### Reconstruir después de cambios
```bash
# Reconstruir todo
docker-compose up --build

# Reconstruir solo un servicio
docker-compose up --build backend
```

---

## 🔧 Desarrollo Local

### Hot Reload

Los cambios se reflejan automáticamente:
- **Backend**: Django detecta cambios y recarga automáticamente
- **Frontend**: Next.js tiene Fast Refresh habilitado

### Instalar nuevas dependencias

**Backend (Python):**
```bash
# Agregar a requirements.txt y reconstruir
docker-compose up --build backend
```

**Frontend (Node):**
```bash
# Instalar dentro del contenedor
docker-compose exec frontend npm install paquete

# O agregar a package.json y reconstruir
docker-compose up --build frontend
```

---

## 🗄️ Base de Datos

### Acceder a PostgreSQL

```bash
# Conectar al contenedor de PostgreSQL
docker-compose exec db psql -U postgres -d tarifas_db

# Comandos útiles en psql:
# \dt          - Listar tablas
# \d table     - Describir tabla
# \q           - Salir
```

### Resetear la Base de Datos

```bash
# Detener servicios y eliminar volumen
docker-compose down -v

# Volver a levantar (creará DB nueva)
docker-compose up --build
```

### Backup de la Base de Datos

```bash
# Crear backup
docker-compose exec db pg_dump -U postgres tarifas_db > backup.sql

# Restaurar backup
docker-compose exec -T db psql -U postgres tarifas_db < backup.sql
```

---

## 🧪 Testing

### Backend
```bash
docker-compose exec backend python manage.py test
```

### Frontend
```bash
docker-compose exec frontend npm test
```

---

## 📝 Endpoints API Principales

### Autenticación
- `POST /api/auth/register/` - Registro
- `POST /api/auth/login/` - Login (obtiene JWT)
- `POST /api/auth/refresh/` - Refresh token
- `GET /api/profile/` - Ver perfil
- `PATCH /api/profile/` - Actualizar perfil

### Cálculos
- `GET /api/calculations/` - Listar cálculos
- `POST /api/calculations/` - Crear cálculo
- `GET /api/calculations/{id}/` - Detalle
- `PUT /api/calculations/{id}/` - Actualizar
- `DELETE /api/calculations/{id}/` - Eliminar
- `POST /api/calculations/{id}/recalculate/` - Recalcular
- `GET /api/calculations/summary/` - Resumen estadístico

### Configuraciones
- `GET /api/tax-configs/` - Configuraciones de impuestos
- `GET /api/tax-configs/by_country/?country=Chile` - Por país

---

## 🚢 Preparar para Producción

### 1. Cambiar Variables de Entorno

Edita `.env` para producción:
```bash
DEBUG=False
SECRET_KEY=tu-secret-key-super-segura-generada
ALLOWED_HOSTS=tu-dominio.com,www.tu-dominio.com
CORS_ORIGINS=https://tu-frontend.com
```

### 2. Build de Producción

```bash
# Frontend
docker-compose exec frontend npm run build

# Backend (collectstatic)
docker-compose exec backend python manage.py collectstatic --no-input
```

### 3. Deploy (Ver README de cada servicio)

- **Backend**: Railway, Render, o cualquier servicio con Docker
- **Frontend**: Vercel, Netlify (sin Docker) o Railway (con Docker)

---

## 🐛 Troubleshooting

### El frontend no se conecta al backend

**Solución**: Verifica que `NEXT_PUBLIC_API_URL` en `.env` apunte a `http://localhost:8000/api`

### Error de permisos en entrypoint.sh

```bash
chmod +x backend/entrypoint.sh
docker-compose up --build
```

### Puerto ya en uso

```bash
# Cambiar puertos en docker-compose.yml
ports:
  - "8001:8000"  # Backend
  - "3001:3000"  # Frontend
```

### La base de datos no inicia

```bash
# Ver logs de PostgreSQL
docker-compose logs db

# Resetear volúmenes
docker-compose down -v
docker-compose up --build
```

### Cambios no se reflejan

```bash
# Forzar rebuild sin caché
docker-compose build --no-cache
docker-compose up
```

---

## 📚 Recursos Adicionales

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Next.js Documentation](https://nextjs.org/docs)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Tailwind CSS](https://tailwindcss.com/docs)

---

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama feature: `git checkout -b feature/nueva-funcionalidad`
3. Commit tus cambios: `git commit -am 'Agrega nueva funcionalidad'`
4. Push a la rama: `git push origin feature/nueva-funcionalidad`
5. Abre un Pull Request

---

## 📄 Licencia

MIT License - Ver archivo LICENSE para más detalles

---

## 👤 Autor

**Tu Nombre**
- GitHub: [@tu-usuario](https://github.com/tu-usuario)
- LinkedIn: [Tu Perfil](https://linkedin.com/in/tu-perfil)
- Portfolio: [tu-sitio.com](https://tu-sitio.com)

---

## ⭐ Características Implementadas

- ✅ Autenticación JWT
- ✅ CRUD de cálculos de tarifas
- ✅ Cálculo automático considerando impuestos
- ✅ Historial de cálculos por usuario
- ✅ Dashboard interactivo
- ✅ Responsive design
- ✅ Docker Compose setup completo
- ✅ Hot reload en desarrollo
- ✅ Admin de Django configurado

## 🎯 Roadmap Futuro

- [ ] Integración con Toggl para tracking de tiempo
- [ ] Gráficos y análisis de rentabilidad
- [ ] Comparativas por industria
- [ ] Sistema de recomendaciones basado en datos
- [ ] Comunidad por rubros
- [ ] Marketplace de asesorías profesionales
- [ ] Panel de aptitud para crédito hipotecario
