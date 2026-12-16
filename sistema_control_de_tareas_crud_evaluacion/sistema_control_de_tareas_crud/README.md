# Sistema de Control de Tareas (CBV + Permisos + API REST + OpenAPI)

Aplicación web en Django con vistas basadas en clases (CBV), autenticación y control de sesiones, permisos CRUD por grupos, API REST con Django REST Framework y documentación interactiva OpenAPI con `drf-yasg` (Swagger y ReDoc).

## Cómo activar y ejecutar

1. Crea tu archivo `.env` a partir de `.env.example` y asigna tu `SECRET_KEY` (y credenciales MySQL si usas `DB_ENGINE=django.db.backends.mysql`):
   ```powershell
   copy .env.example .env
   ```
2. Activa tu entorno virtual e instala las dependencias:
   ```powershell
   pip install -r requirements.txt
   ```
3. Verifica la configuración y aplica las migraciones:
   ```powershell
   python manage.py check
   python manage.py migrate
   ```
4. Crea los grupos y permisos iniciales (`AdministradorTareas` y `LectorTareas`) y un superusuario:
   ```powershell
   python manage.py setup_roles
   python manage.py createsuperuser
   ```
5. Ejecuta las pruebas y levanta el servidor:
   ```powershell
   python manage.py test
   python manage.py runserver
   ```

## Rutas principales

- `http://127.0.0.1:8000/` — Inicio
- `http://127.0.0.1:8000/accounts/login/` — Inicio de sesión
- `http://127.0.0.1:8000/tareas/` — Listado y CRUD de tareas
- `http://127.0.0.1:8000/admin/` — Administración de usuarios, grupos y permisos
- `http://127.0.0.1:8000/api/tareas/` — API REST
- `http://127.0.0.1:8000/swagger/` — Documentación Swagger UI
- `http://127.0.0.1:8000/redoc/` — Documentación ReDoc
