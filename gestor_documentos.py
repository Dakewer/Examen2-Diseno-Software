# ejercicio2_gestor_documentos.py
from datetime import datetime
import json
from abc import ABC, abstractmethod

"""
    IDEAS

    1) SOLID/ABSTRACT FACTORY: Generar una clase Reporte
    2) PATRÓN TEMPLATE: Para manejar los diferentes tipos de documentos
    3) PATRÓN DECORATOR: Para trabajar el método de delivery
    4) Hacer UML
"""

# 1) SOLID/ABSTRACT FACTORY: Generar una clase Reporte
class Reporte(ABC):
    @abstractmethod
    def generar(self, data: dict) -> str:
        pass

class ReporteVentas(Reporte):
    def generar(self, data):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        contenido = "=" * 60 + "\n"
        contenido += "           REPORTE DE VENTAS\n"
        contenido += "=" * 60 + "\n"
        contenido += f"Fecha de generación: {timestamp}\n\n"

        total = sum(item['amount'] for item in data['sales'])
        contenido += f"Total de ventas: ${total:.2f}\n"
        contenido += f"Número de transacciones: {len(data['sales'])}\n"
        contenido += f"Periodo: {data['period']}\n\n"
        contenido += "Detalle de ventas:\n"
        contenido += "-" * 60 + "\n"
        for s in data['sales']:
            contenido += f"  • Producto: {s['product']} - ${s['amount']:.2f}\n"

        return contenido

class ReporteInventario(Reporte):
    def generar(self, data):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        contenido = "=" * 60 + "\n"
        contenido += "           REPORTE DE INVENTARIO\n"
        contenido += "=" * 60 + "\n"
        contenido += f"Fecha de generación: {timestamp}\n\n"

        total_items = sum(item['quantity'] for item in data['items'])
        categorias = len(set(item['category'] for item in data['items']))
        contenido += f"Total de productos: {total_items}\n"
        contenido += f"Categorías: {categorias}\n\n"

        contenido += "Inventario actual:\n"
        contenido += "-" * 60 + "\n"
        for item in data['items']:
            contenido += f"  • {item['name']} ({item['category']}): {item['quantity']} unidades\n"

        return contenido

class ReporteFinanciero(Reporte):
    def generar(self, data):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        contenido = "=" * 60 + "\n"
        contenido += "           REPORTE FINANCIERO\n"
        contenido += "=" * 60 + "\n"
        contenido += f"Fecha de generación: {timestamp}\n\n"

        contenido += f"Ingresos: ${data['income']:.2f}\n"
        contenido += f"Gastos: ${data['expenses']:.2f}\n"
        contenido += f"Balance: ${data['income'] - data['expenses']:.2f}\n"
        return contenido

class ReportFactory:
    @staticmethod
    def crear(tipo: str) -> Reporte:
        if tipo == "sales":
            return ReporteVentas()
        if tipo == "inventory":
            return ReporteInventario()
        if tipo == "financial":
            return ReporteFinanciero()
        raise ValueError("Tipo de reporte inválido")


# 2) PATRÓN TEMPLATE: Para manejar los diferentes tipos de documentos
class Formateador(ABC):
    def formatear(self, contenido: str) -> str:
        self._mensaje()
        return self._generar(contenido)

    @abstractmethod
    def _mensaje(self):
        pass

    @abstractmethod
    def _generar(self, contenido: str) -> str:
        pass

class PDFFormatter(Formateador):
    def _mensaje(self):
        print("Generando reporte en formato PDF...")

    def _generar(self, contenido):
        return f"[PDF FORMAT]\n{contenido}\n[END PDF]"


class ExcelFormatter(Formateador):
    def _mensaje(self):
        print("Generando reporte en formato Excel...")

    def _generar(self, contenido):
        return f"[EXCEL FORMAT]\n{contenido}\n[END EXCEL]"


class HTMLFormatter(Formateador):
    def _mensaje(self):
        print("Generando reporte en formato HTML...")

    def _generar(self, contenido):
        return f"<html><body><pre>{contenido}</pre></body></html>"


def obtener_formateador(fmt: str) -> Formateador:
    return {
        "pdf": PDFFormatter(),
        "excel": ExcelFormatter(),
        "html": HTMLFormatter()
    }[fmt]


# 3) PATRÓN DECORATOR: Para trabajar el método de delivery
class Delivery(ABC):
    @abstractmethod
    def enviar(self, contenido: str, tipo: str, formato: str):
        pass

class EmailDelivery(Delivery):
    def enviar(self, contenido, tipo, formato):
        print("Enviando reporte por email...")
        print("Destinatario: admin@company.com")

class DownloadDelivery(Delivery):
    def enviar(self, contenido, tipo, formato):
        nombre = f"report_{tipo}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{formato}"
        print(f"Reporte disponible para descarga: {nombre}")

class CloudDelivery(Delivery):
    def enviar(self, contenido, tipo, formato):
        print("Subiendo reporte a la nube...")
        print(f"URL: https://cloud.company.com/reports/{tipo}")

class DeliveryDecorator(Delivery):
    def __init__(self, wrapper: Delivery):
        self.wrapper = wrapper

    def enviar(self, contenido, tipo, formato):
        self.wrapper.enviar(contenido, tipo, formato)


class LoggingDelivery(DeliveryDecorator):
    def enviar(self, contenido, tipo, formato):
        print("Inicio entrega")
        super().enviar(contenido, tipo, formato)
        print("Fin entrega")

class ReportSystem:
    def __init__(self):
        self.historial = []

    def generate_report(self, tipo, data, formato, delivery: Delivery):
        reporte = ReportFactory.crear(tipo)
        contenido = reporte.generar(data)

        formateador = obtener_formateador(formato)
        contenido_formateado = formateador.formatear(contenido)

        delivery.enviar(contenido_formateado, tipo, formato)

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.historial.append({
            "type": tipo,
            "format": formato,
            "delivery": delivery.__class__.__name__,
            "timestamp": timestamp
        })

        print("\nReporte generado exitosamente\n")
        print(contenido_formateado)
        print("\n" + "=" * 60 + "\n")
        return contenido_formateado

    def get_report_history(self):
        return self.historial


# Código de prueba
if __name__ == "__main__":
    system = ReportSystem()

    sales_data = {
        'period': 'Enero 2024',
        'sales': [
            {'product': 'Laptop HP', 'amount': 899.99},
            {'product': 'Mouse Logitech', 'amount': 25.50},
            {'product': 'Teclado Mecánico', 'amount': 120.00},
            {'product': 'Monitor LG 24"', 'amount': 199.99}
        ]
    }

    system.generate_report("sales", sales_data, "pdf", LoggingDelivery(EmailDelivery()))

    inventory_data = {
        'items': [
            {'name': 'Laptop HP', 'category': 'Computadoras', 'quantity': 15},
            {'name': 'Mouse Logitech', 'category': 'Accesorios', 'quantity': 50},
            {'name': 'Teclado Mecánico', 'category': 'Accesorios', 'quantity': 30},
            {'name': 'Monitor LG', 'category': 'Pantallas', 'quantity': 20}
        ]
    }

    system.generate_report("inventory", inventory_data, "excel", LoggingDelivery(DownloadDelivery()))
    financial_data = {'income': 50000.00, 'expenses': 32000.00}
    system.generate_report("financial", financial_data, "html", LoggingDelivery(CloudDelivery()))

    print("\nHISTORIAL DE REPORTES GENERADOS:")
    print(json.dumps(system.get_report_history(), indent=2, ensure_ascii=False))