# Sistema de Pagos

El archivo payment_service.py procesa pagos y valida tarjetas bancarias.

payment_service.py se comunica con billing_api.py para registrar transacciones.

La tabla transacciones almacena:
- transaction_id
- customer_id
- total_amount

El campo total_amount representa el monto total de la compra.

El endpoint principal es:

POST /api/payments

Cuando un pago falla, payment_service.py registra errores en payment_logs.py.

billing_api.py genera comprobantes electrónicos.