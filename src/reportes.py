# Funciones para calcular las estadísticas de las PQRS.

from datetime import date
from .archivos import obtener_todos


def calcular_estadisticas():
    registros = obtener_todos()
    cantidad_tipos = {"Petición": 0, "Queja": 0, "Reclamo": 0, "Sugerencia": 0}
    cantidad_mascotas = {"Perro": 0, "Gato": 0}
    cantidad_estados = {"Registrada": 0, "En proceso": 0, "Solucionada": 0}
    dias_respuesta = []
    mas_antigua = None
    proximas = []

    for registro in registros:
        tipo = registro["tipo_solicitud"]
        mascota = registro["tipo_mascota"]
        estado = registro["estado_peticion"]

        if tipo in cantidad_tipos:
            cantidad_tipos[tipo] += 1
        if mascota in cantidad_mascotas:
            cantidad_mascotas[mascota] += 1
        if estado in cantidad_estados:
            cantidad_estados[estado] += 1

        if estado == "Solucionada" and registro["fecha_respuesta"] != "":
            fecha1 = date.fromisoformat(registro["fecha_radicacion"])
            fecha2 = date.fromisoformat(registro["fecha_respuesta"])
            dias_respuesta.append((fecha2 - fecha1).days)

        if estado != "Solucionada":
            if mas_antigua is None or registro["fecha_radicacion"] < mas_antigua["fecha_radicacion"]:
                mas_antigua = registro
            limite = date.fromisoformat(registro["fecha_maxima_respuesta"])
            restantes = (limite - date.today()).days
            if restantes <= 5:
                proximas.append((registro, restantes))

    promedio = None
    if len(dias_respuesta) > 0:
        promedio = round(sum(dias_respuesta) / len(dias_respuesta))

    return {
        "promedio": promedio,
        "tipos": cantidad_tipos,
        "mascotas": cantidad_mascotas,
        "estados": cantidad_estados,
        "antigua": mas_antigua,
        "proximas": proximas
    }
