# ejercicio1_tienda_online.py
import json
from abc import ABC, abstractmethod
from datetime import datetime

"""
    IDEAS
    1) PATRÓN BUILDER: Crear una clase abstracta Notification
    2) SOLID: Implementar clases de Notification para EMAIL, SMS & DEVICE  
    3) SOLID: Crear una clase para procesar los pedidos y separarlo de OrderNotificationSystem
    4) PATRON DECORATOR: Crear una clase Cliente para indicar si un cliente es Premium o No 
        en caso de serlo se le notificara de los 3 medios disponibles 
    5) Hacer UML 
"""

# 1) PATRÓN BUILDER: Crear una clase abstracta Notification
class Notification(ABC):
    @abstractmethod
    def send(self, customer, order_data):
        pass

# 2) SOLID: Implementar clases de Notification para EMAIL, SMS & DEVICE
class EmailNotification(Notification):
    def send(self, customer, order_data):
        message = f"Estimado {customer.name}, su pedido #{order_data['order_id']} por ${order_data['total']} ha sido confirmado."
        return {
            "type": "email",
            "to": customer.email,
            "message": message,
            "timestamp": datetime.now().isoformat()
        }

class SMSNotification(Notification):
    def send(self, customer, order_data):
        message = f"Pedido #{order_data['order_id']} confirmado. Total: ${order_data['total']}."
        return {
            "type": "sms",
            "to": customer.phone,
            "message": message,
            "timestamp": datetime.now().isoformat()
        }

class DeviceNotification(Notification):
    def send(self, customer, order_data):
        message = f"¡Pedido confirmado! #{order_data['order_id']} - ${order_data['total']}"
        return {
            "type": "push",
            "to": customer.device_id,
            "message": message,
            "timestamp": datetime.now().isoformat()
        }

# 3) SOLID: Crear una clase para procesar los pedidos y separarlo de OrderNotificationSystem
class NotificationService:
    def __init__(self):
        self.history = []

    def notifyCustomer(self, customer, order_data):
        channels = customer.getNotification()
        for notification in channels:
            data = notification.send(customer, order_data)
            self.history.append(data)
            self.printNotification(data)

    def printNotification(self, data):
        print(f"[{data['type'].upper()}] enviado a {data['to']}")
        print(f"Mensaje: {data['message']}\n")

    def get_history(self):
        return self.history

class OrderProcessor:
    def __init__(self, notification_service):
        self.notification_service = notification_service

    def process_order(self, order_data, customer):
        print(f"\n{'=' * 50}")
        print(f"Procesando pedido #{order_data['order_id']}")
        print(f"Cliente: {customer.name}")
        print(f"Total: ${order_data['total']}")
        print(f"{'=' * 50}\n")

        self.notification_service.notifyCustomer(customer, order_data)

# 4)PATRON DECORATOR: Crear una clase Cliente para indicar si un cliente es Premium o No
#        en caso de serlo se le notificara de los 3 medios disponibles
class Cliente:
    def __init__(self, name, email, phone, device_id):
        self.name = name
        self.email = email
        self.phone = phone
        self.device_id = device_id

    def getNotification(self):
        return [EmailNotification()]


class ClientePremium(Cliente):
    def getNotification(self):
        return [
            EmailNotification(),
            SMSNotification(),
            DeviceNotification()
        ]

# Código de prueba
if __name__ == "__main__":
    notification_service = NotificationService()
    processor = OrderProcessor(notification_service)

    # Cliente premium
    customer1 = ClientePremium(
        "Ana García",
        "ana.garcia@email.com",
        "+34-600-123-456",
        "DEVICE-ABC-123"
    )

    order1 = {
        "order_id": "ORD-001",
        "total": 150.50
    }

    processor.process_order(order1, customer1)

    # Cliente estándar
    customer2 = Cliente(
        "Carlos Ruiz",
        "carlos.ruiz@email.com",
        "+34-600-789-012",
        "DEVICE-XYZ-789"
    )

    order2 = {
        "order_id": "ORD-002",
        "total": 75.00
    }

    processor.process_order(order2, customer2)

    # Mostrar historial final
    print("\n" + "=" * 50)
    print("HISTORIAL DE NOTIFICACIONES")
    print("=" * 50)
    print(json.dumps(notification_service.get_history(), indent=2, ensure_ascii=False))