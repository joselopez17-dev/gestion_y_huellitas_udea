# Funciones para calcular las estadísticas de las PQRS.

from datetime import date
from .archivos import obtener_todos


def calcular_estadisticas():
    registros = obtener_todos()
    cantidad_tipos = {"Petición": 0, "Queja": 0, "Reclamo": 0, "Sugerencia": 0}
    cantidad_mascotas = {"Perro": 0, "Gato": 0}
    cantidad_estados = {"Registrada": 0, "En proceso": 0, "Solucionada": 0}
    dias_respuesta = []
    activas = []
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
            activas.append(registro)
            limite = date.fromisoformat(registro["fecha_maxima_respuesta"])
            restantes = (limite - date.today()).days
            if restantes <= 5:
                proximas.append((registro, restantes))

    # Busca la fecha más antigua entre las PQRS activas.
    fecha_minima = ""
    for registro in activas:
        if fecha_minima == "" or registro["fecha_radicacion"] < fecha_minima:
            fecha_minima = registro["fecha_radicacion"]

    # Si varias PQRS comparten esa fecha, se guardan todas.
    antiguas = []
    for registro in activas:
        if registro["fecha_radicacion"] == fecha_minima:
            antiguas.append(registro)

    promedio = None
    if len(dias_respuesta) > 0:
        promedio = round(sum(dias_respuesta) / len(dias_respuesta))

    return {
        "promedio": promedio,
        "tipos": cantidad_tipos,
        "mascotas": cantidad_mascotas,
        "estados": cantidad_estados,
        "antiguas": antiguas,
        "proximas": proximas
    }


def texto_estadisticas(datos):
    # Convierte las estadísticas en una lista de líneas para mostrar y exportar.
    lineas = []
    lineas.append("ESTADÍSTICAS DE PQRS - " + date.today().isoformat())
    lineas.append("")
    if datos["promedio"] is None:
        lineas.append("Promedio de días de respuesta: Sin datos (no hay PQRS solucionadas)")
    else:
        lineas.append("Promedio de días de respuesta: " + str(datos["promedio"]))

    lineas.append("")
    lineas.append("Cantidad por tipo:")
    for tipo in datos["tipos"]:
        lineas.append("  " + tipo + ": " + str(datos["tipos"][tipo]))

    lineas.append("")
    lineas.append("Cantidad por mascota:")
    for mascota in datos["mascotas"]:
        lineas.append("  " + mascota + ": " + str(datos["mascotas"][mascota]))

    lineas.append("")
    lineas.append("Cantidad por estado:")
    for estado in datos["estados"]:
        lineas.append("  " + estado + ": " + str(datos["estados"][estado]))

    lineas.append("")
    lineas.append("PQRS activas más antiguas:")
    if len(datos["antiguas"]) == 0:
        lineas.append("  No hay PQRS activas.")
    else:
        for registro in datos["antiguas"]:
            lineas.append("  " + registro["tipo_solicitud"] + " " + registro["id"]
                          + " - radicada el " + registro["fecha_radicacion"])

    lineas.append("")
    lineas.append("PQRS vencidas o próximas a vencer (5 días o menos):")
    if len(datos["proximas"]) == 0:
        lineas.append("  No hay PQRS próximas a vencer.")
    else:
        for registro, dias in datos["proximas"]:
            lineas.append("  " + registro["tipo_solicitud"] + " " + registro["id"]
                          + " - días restantes: " + str(dias))
    return lineas