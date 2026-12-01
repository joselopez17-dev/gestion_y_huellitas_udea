# Funciones para guardar, consultar y actualizar archivos de texto.

import os
from datetime import date, datetime, timedelta


ARCHIVOS = {
    "Petición": "data/Peticion.txt",
    "Queja": "data/Queja.txt",
    "Reclamo": "data/Reclamo.txt",
    "Sugerencia": "data/Sugerencia.txt"
}

CAMPOS = [
    "id", "nombre_completo", "tipo_documento", "numero_documento",
    "tipo_telefono", "telefono_contacto", "correo_electronico", "direccion",
    "tipo_solicitud", "fecha_radicacion", "fecha_maxima_respuesta",
    "canal_recepcion", "asunto_titulo", "descripcion_detallada",
    "tipo_mascota", "campus_relacionado", "estado_peticion",
    "estado_inicial", "fecha_respuesta", "fecha_registro_sistema"
]


def preparar_archivos():
    if not os.path.exists("data"):
        os.makedirs("data")
    for tipo in ARCHIVOS:
        archivo = open(ARCHIVOS[tipo], "a", encoding="utf-8")
        archivo.close()


def leer_registros(tipo):
    preparar_archivos()
    registros = []
    archivo = open(ARCHIVOS[tipo], "r", encoding="utf-8")
    for linea in archivo:
        datos = linea.strip().split("|")
        if len(datos) == len(CAMPOS):
            registro = {}
            for i in range(len(CAMPOS)):
                registro[CAMPOS[i]] = datos[i]
            registros.append(registro)
    archivo.close()
    return registros


def obtener_todos():
    registros = []
    for tipo in ARCHIVOS:
        lista = leer_registros(tipo)
        for registro in lista:
            registros.append(registro)
    return registros


def guardar_pqrs(datos):
    registros = leer_registros(datos["tipo_solicitud"])
    nuevo_id = len(registros) + 1
    fecha = date.fromisoformat(datos["fecha_radicacion"])
    fecha_limite = fecha + timedelta(days=30)

    registro = {}
    for campo in CAMPOS:
        registro[campo] = datos.get(campo, "")
    registro["id"] = str(nuevo_id)
    registro["fecha_maxima_respuesta"] = fecha_limite.isoformat()
    registro["estado_peticion"] = "Registrada"
    registro["estado_inicial"] = "Registrada"
    registro["fecha_respuesta"] = ""
    registro["fecha_registro_sistema"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    valores = []
    for campo in CAMPOS:
        valor = str(registro[campo]).replace("|", "/").replace("\\n", " ")
        valores.append(valor)

    archivo = open(ARCHIVOS[datos["tipo_solicitud"]], "a", encoding="utf-8")
    archivo.write("|".join(valores) + "\\n")
    archivo.close()
    return nuevo_id


def buscar_pqrs(tipo, identificador):
    registros = leer_registros(tipo)
    for registro in registros:
        if registro["id"] == str(identificador):
            return registro
    return None


def actualizar_registro(tipo, identificador, nuevo_estado):
    registros = leer_registros(tipo)
    encontrado = False
    for registro in registros:
        if registro["id"] == str(identificador):
            if registro["estado_peticion"] == "Registrada" and nuevo_estado == "En proceso":
                registro["estado_peticion"] = nuevo_estado
                encontrado = True
            elif registro["estado_peticion"] == "En proceso" and nuevo_estado == "Solucionada":
                registro["estado_peticion"] = nuevo_estado
                registro["fecha_respuesta"] = date.today().isoformat()
                encontrado = True
    if encontrado:
        archivo = open(ARCHIVOS[tipo], "w", encoding="utf-8")
        for registro in registros:
            valores = []
            for campo in CAMPOS:
                valores.append(str(registro[campo]).replace("|", "/"))
            archivo.write("|".join(valores) + "\\n")
        archivo.close()
    return encontrado


def construir_radicado(registro):
    lineas = []
    lineas.append("GESTIÓN Y HUELLITAS UDEA".center(118))
    lineas.append("COMPROBANTE DE RADICACIÓN DE PQRS".center(118))
    lineas.append("-" * 118)
    campos = [
        ("Consecutivo", registro["id"]),
        ("Tipo de solicitud", registro["tipo_solicitud"]),
        ("Fecha de radicación", registro["fecha_radicacion"]),
        ("Fecha de registro", registro["fecha_registro_sistema"]),
        ("Fecha máxima de respuesta", registro["fecha_maxima_respuesta"]),
        ("Estado", registro["estado_inicial"]),
        ("Nombre", registro["nombre_completo"]),
        ("Documento", registro["tipo_documento"] + " " + registro["numero_documento"]),
        ("Teléfono", registro["telefono_contacto"]),
        ("Correo", registro["correo_electronico"]),
        ("Dirección", registro["direccion"] or "N/A"),
        ("Canal", registro["canal_recepcion"]),
        ("Mascota", registro["tipo_mascota"]),
        ("Campus", registro["campus_relacionado"]),
        ("Asunto", registro["asunto_titulo"])
    ]
    for etiqueta, valor in campos:
        texto = etiqueta + ": " + str(valor)
        while len(texto) > 116:
            lineas.append(texto[:116])
            texto = texto[116:]
        lineas.append(texto)
    lineas.append("-" * 118)

    contenido = ""
    for linea in lineas:
        contenido += "|" + linea[:118].ljust(118) + "|\\n"
    return contenido


def guardar_radicado(registro):
    if not os.path.exists("data/radicados"):
        os.makedirs("data/radicados")
    nombre = ARCHIVOS[registro["tipo_solicitud"]].split("/")[1].replace(".txt", "")
    ruta = "data/radicados/" + nombre + "_" + registro["id"].zfill(6) + ".txt"
    archivo = open(ruta, "w", encoding="utf-8")
    archivo.write(construir_radicado(registro))
    archivo.close()
    return ruta
