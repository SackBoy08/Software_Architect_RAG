# Sistema de Inventario

El archivo inventory_service.py administra el stock de productos y controla las bodegas.

El servicio inventory_service.py se comunica con warehouse_api.py para consultar disponibilidad de inventario.

La tabla inventario almacena:
- product_id
- warehouse_id
- stock

El campo stock representa la cantidad disponible de productos.

El endpoint principal es:

GET /api/inventory

warehouse_api.py administra movimientos entre bodegas.

Cuando el stock llega a cero, inventory_service.py envía alertas al sistema notification_service.py.