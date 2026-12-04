
from datetime import datetime


class GestorSolicitudesESP32:

    def __init__(self):
        self.solicitudes_pendientes = {}
        self.contador = 0

    def registrar_deteccion(self, restaurante, direccion):
        self.contador += 1

        solicitud = {
            "id": self.contador,
            "restaurante": restaurante,
            "direccion": direccion,
            "estado": "pendiente",
            "fecha": datetime.now()
        }

        self.solicitudes_pendientes[self.contador] = solicitud

        return solicitud

    def consultar_pendientes(self):
        return list(self.solicitudes_pendientes.values())

    def confirmar_solicitud(self, id_solicitud):

        solicitud = self.solicitudes_pendientes.get(id_solicitud)

        if solicitud is None:
            return False

        if solicitud["estado"] != "pendiente":
            return False

        solicitud["estado"] = "confirmada"

        return True

    def rechazar_solicitud(self, id_solicitud):

        solicitud = self.solicitudes_pendientes.get(id_solicitud)

        if solicitud is None:
            return False

        if solicitud["estado"] != "pendiente":
            return False

        solicitud["estado"] = "rechazada"

        return True
