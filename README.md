# Tienda Local — Backend API

API REST para sistema de punto de venta orientado a tiendas de abarrotes y tortillerías.
Construida con Django + DRF, base de datos en Supabase (PostgreSQL), autenticación JWT.

> Repositorio del frontend: [tienda-local-frontend](https://github.com/netogithub/tienda-local-frontend)

## Stack

| Capa | Tecnología |
|------|-----------|
| Framework | Django 4.2 + Django REST Framework |
| Autenticación | SimpleJWT |
| Base de datos | Supabase (PostgreSQL) |
| Hosting | Render.com |

## Setup local

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt

cp .env.example .env
# Editar .env con tus datos de Supabase
```

Variables requeridas en `.env`:

```
SECRET_KEY=
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=tu_password
DB_HOST=db.xxxx.supabase.co
DB_PORT=5432
```

```bash
python manage.py makemigrations accounts
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Endpoints

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/api/auth/registro/` | Crear cuenta |
| POST | `/api/auth/token/` | Login → JWT |
| POST | `/api/auth/token/refresh/` | Renovar token |
| GET | `/api/auth/perfil/` | Perfil del usuario |
| GET/POST | `/api/productos/` | Catálogo de productos |
| GET/POST | `/api/ventas/` | Ventas |
| POST | `/api/sync/ventas/` | Sincronización offline |
| POST | `/api/integraciones/sheets/exportar/` | Export Google Sheets (Pro) |

## Deploy en Render

1. Nuevo Web Service → conectar este repositorio
2. Agregar variables de entorno en el panel de Render
3. Render ejecuta `python manage.py migrate` automáticamente en cada deploy

## Fases del proyecto

- [x] **Fase 1** — Estructura base Django + Supabase
- [ ] **Fase 2** — Módulos Productos, Inventario, Ventas
- [ ] **Fase 3** — Sincronización offline completa
- [ ] **Fase 4** — Reportes + exportación PDF/Excel
- [ ] **Fase 5** — Google Sheets + límites de plan
- [ ] **Fase 6** — Empaquetado y distribución