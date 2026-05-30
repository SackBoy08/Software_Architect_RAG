# Sistema de Autenticación

El archivo auth_service.py administra la autenticación de usuarios.

El servicio utiliza JWT para validar sesiones activas.

La API login_api.py recibe credenciales desde el frontend.

El campo customer_id se utiliza para identificar usuarios autenticados.

La tabla clientes almacena:
- customer_id
- email
- password_hash

El servicio auth_service.py se comunica con login_api.py para validar credenciales.

El endpoint principal es:

POST /api/login

El sistema registra sesiones activas en session_manager.py.