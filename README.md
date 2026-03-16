# cocobots

Proyecto Django para administrar clientes, bots, conversaciones y la integracion con n8n/WhatsApp.

## Objetivo de este README

Esta guia sirve como mapa rapido del repositorio para que otra persona pueda entender:

- que hace cada carpeta
- que archivo tocar segun el cambio
- que partes son codigo editable y que partes son archivos generados

## Estructura general del proyecto

Se omiten los archivos internos del admin dentro de `staticfiles/` para no llenar el README con ruido.

```text
.
|-- README.md
|-- .gitignore
`-- cocobots/
    |-- manage.py
    |-- requirements.txt
    |-- bots/
    |   |-- __init__.py
    |   |-- admin.py
    |   |-- apps.py
    |   |-- forms.py
    |   |-- models.py
    |   |-- tests.py
    |   |-- urls.py
    |   |-- views.py
    |   |-- migrations/
    |   |   `-- __init__.py
    |   `-- templates/
    |       |-- selectBot.html
    |       `-- bots/
    |           |-- dashboard.html
    |           |-- bot_detail.html
    |           `-- conversation_detail.html
    |-- cocobots/
    |   |-- __init__.py
    |   |-- asgi.py
    |   |-- settings.py
    |   |-- urls.py
    |   `-- wsgi.py
    |-- core/
    |   |-- __init__.py
    |   |-- admin.py
    |   |-- apps.py
    |   |-- forms.py
    |   |-- models.py
    |   |-- tests.py
    |   |-- urls.py
    |   |-- views.py
    |   |-- migrations/
    |   |   |-- 0001_initial.py
    |   |   |-- 0002_alter_customuser_username.py
    |   |   |-- 0003_delete_role_alter_customuser_managers_and_more.py
    |   |   |-- 0004_customuser_accepted_terms_and_manager.py
    |   |   |-- 0005_whatsapp_integration_fields.py
    |   |   `-- __init__.py
    |   `-- templates/
    |       `-- core/
    |           |-- base.html
    |           |-- index.html
    |           |-- login.html
    |           `-- signup.html
    |-- docs/
    |   `-- N8N_WHATSAPP_BOT_SETUP.md
    |-- static/
    |   |-- css/
    |   |   `-- liquid.css
    |   `-- img/
    |       |-- favicon.ico
    |       `-- logo.png
    |-- staticfiles/
    |   |-- css/
    |   |   `-- liquid.css
    |   |-- img/
    |   |   |-- favicon.ico
    |   |   `-- logo.png
    |   `-- admin/
    |       |-- css/
    |       |-- img/
    |       `-- js/
    `-- team/
        |-- __init__.py
        |-- admin.py
        |-- apps.py
        |-- forms.py
        |-- models.py
        |-- tests.py
        |-- urls.py
        |-- views.py
        |-- migrations/
        |   `-- __init__.py
        `-- templates/
            `-- team/
                |-- bot_list.html
                |-- client_detail.html
                |-- client_list.html
                `-- user_management.html
```

## Que hace cada carpeta

### `cocobots/`

Carpeta raiz del proyecto Django. Aqui estan el comando principal de Django, las dependencias y todas las apps.

- `manage.py`: punto de entrada para comandos como `runserver`, `migrate`, `test`.
- `requirements.txt`: dependencias Python del proyecto.

### `cocobots/cocobots/`

Configuracion global del proyecto.

- `settings.py`: configuracion central de Django, base de datos, apps instaladas, archivos estaticos y secreto del webhook de n8n.
- `urls.py`: rutas raiz del proyecto. Monta `core`, `bots` y `team`, y tambien expone webhooks de WhatsApp en la raiz.
- `asgi.py` y `wsgi.py`: puntos de entrada para despliegue.

### `cocobots/core/`

Modulo base de autenticacion y tambien lugar donde hoy vive casi todo el modelo de datos del sistema.

- `models.py`: archivo mas importante a nivel de datos. Aqui estan `CustomUser`, `ClientAccount`, `ClientUserMembership`, `Bot`, `BotAssignment`, `EndUser`, `Conversation`, `Message`, `MessageLog`, `AuditLog` y `ErrorLog`.
- `views.py`: flujo publico de inicio, login, signup y logout.
- `forms.py`: validaciones para registro y login.
- `urls.py`: rutas de autenticacion.
- `templates/core/`: vistas base y pantallas de acceso.
- `migrations/`: historial real de cambios de base de datos.
- `tests.py`: pruebas de registro y autenticacion.
- `admin.py`: registro para Django admin. Hoy esta basico.
- `apps.py`: configuracion de la app.

### `cocobots/team/`

Modulo de operacion interna para administracion de usuarios, clientes y asignacion de bots.

- `views.py`: logica para crear usuarios, listar clientes, crear bots y asignarlos a clientes.
- `forms.py`: formularios de gestion de usuarios y bots.
- `urls.py`: rutas bajo `/team/`.
- `templates/team/`: pantallas internas de administracion.
- `tests.py`: pruebas del modulo de gestion.
- `models.py`: actualmente vacio. No contiene el modelo real de clientes o bots.
- `migrations/`: por ahora solo contiene `__init__.py`.

### `cocobots/bots/`

Modulo del dashboard y de los webhooks de integracion.

- `views.py`: archivo clave para el dashboard, detalle de bot, detalle de conversacion y webhooks inbound, outbound, status y error.
- `urls.py`: rutas bajo `/bots/`.
- `templates/bots/`: dashboard y pantallas de lectura de bots y conversaciones.
- `forms.py`: contiene `MessageForm`, preparado para mensajes, pero hoy no esta conectado en las vistas actuales.
- `tests.py`: pruebas del dashboard de solo lectura y del flujo de webhooks.
- `models.py`: actualmente vacio. Los modelos siguen estando en `core/models.py`.
- `templates/selectBot.html`: plantilla suelta que no aparece conectada a las rutas actuales; parece legado o pendiente de uso.

### `cocobots/docs/`

Documentacion tecnica del proyecto.

- `N8N_WHATSAPP_BOT_SETUP.md`: guia de arquitectura e integracion entre Django, n8n y WhatsApp.

### `cocobots/static/`

Archivos estaticos fuente que si se deben editar cuando cambie la interfaz.

- `css/liquid.css`: estilos principales.
- `img/logo.png` y `img/favicon.ico`: branding basico.

### `cocobots/staticfiles/`

Salida generada de archivos estaticos, normalmente creada por `collectstatic`.

- No se recomienda editar esta carpeta manualmente.
- Si necesitas cambiar estilos o imagenes, modifica primero `static/`.
- Aqui tambien aparecen los assets del admin de Django.

## Donde tocar segun el tipo de cambio

- Si cambias login, signup o logout: revisa `core/views.py`, `core/forms.py`, `core/urls.py` y `core/templates/core/`.
- Si cambias el modelo de datos: revisa primero `core/models.py` y luego crea una migracion nueva.
- Si cambias el dashboard o la vista de conversaciones: revisa `bots/views.py`, `bots/urls.py` y `bots/templates/bots/`.
- Si cambias usuarios internos, clientes o asignacion de bots: revisa `team/views.py`, `team/forms.py`, `team/urls.py` y `team/templates/team/`.
- Si cambias la integracion con n8n o WhatsApp: revisa `bots/views.py`, `cocobots/urls.py` y `docs/N8N_WHATSAPP_BOT_SETUP.md`.
- Si cambias configuracion global: revisa `cocobots/settings.py`, `cocobots/urls.py` y `requirements.txt`.
- Si cambias estilos o imagenes: revisa `static/css/liquid.css` y `static/img/`.

## Notas importantes para mantenimiento

- Aunque existen las apps `team` y `bots`, los modelos de negocio estan centralizados en `core/models.py`.
- `team/models.py` y `bots/models.py` hoy funcionan como placeholders.
- Los webhooks de WhatsApp quedaron expuestos en dos lugares: dentro de `/bots/...` y tambien en la raiz `/webhooks/...`.
- No edites migraciones antiguas salvo que sepas exactamente el impacto; en cambios normales crea una migracion nueva.
- Si haces cambios funcionales, revisa y actualiza los `tests.py` de la app correspondiente.
- Si tocas interfaz, recuerda que `staticfiles/` no es la fuente real; la fuente editable esta en `static/`.

## Flujo recomendado antes de modificar algo

1. Identifica si el cambio es de datos, de vistas o de integracion.
2. Revisa primero las rutas en `urls.py` para ubicar la app correcta.
3. Busca la logica en `views.py` o `forms.py`.
4. Si el cambio toca base de datos, pasa por `core/models.py`.
5. Si el cambio toca interfaz, termina revisando la plantilla HTML y `static/css/liquid.css`.
6. Ejecuta pruebas al final con `python manage.py test`.

## Comandos utiles

```bash
python manage.py runserver
python manage.py makemigrations
python manage.py migrate
python manage.py test
```
