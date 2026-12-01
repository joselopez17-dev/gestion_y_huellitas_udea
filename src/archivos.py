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
        valor = str(registro[campo]).replace("|", "/").replace("\n", " ")
        valores.append(valor)

    archivo = open(ARCHIVOS[datos["tipo_solicitud"]], "a", encoding="utf-8")
    archivo.write("|".join(valores) + "\n")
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
            archivo.write("|".join(valores) + "\n")
        archivo.close()
    return encontrado


ANCHO = 120  # Ancho total de cada línea del comprobante.
INTERIOR = ANCHO - 2  # Espacio entre los dos bordes del marco.


def linea_texto(texto):
    # Devuelve una línea con bordes, de exactamente 120 caracteres.
    return "|" + texto.ljust(INTERIOR) + "|\n"


def linea_titulo(titulo):
    # Devuelve una línea separadora con el título de la sección centrado.
    return "+" + (" " + titulo + " ").center(INTERIOR, "-") + "+\n"


def agregar_campos(contenido, campos):
    # Agrega los pares etiqueta: valor y parte los textos largos en varias líneas.
    for etiqueta, valor in campos:
        texto = "  " + etiqueta + ": " + str(valor)
        while len(texto) > INTERIOR:
            contenido += linea_texto(texto[:INTERIOR])
            texto = "    " + texto[INTERIOR:]
        contenido += linea_texto(texto)
    return contenido


def construir_radicado(registro):
    contenido = "+" + "-" * INTERIOR + "+\n"
    contenido += linea_texto("COMPROBANTE DE RADICACIÓN DE PQRS".center(INTERIOR))
    contenido += linea_texto("GESTIÓN Y HUELLITAS UDEA".center(INTERIOR))

    contenido += linea_titulo("DATOS DEL RADICADO")
    contenido = agregar_campos(contenido, [
        ("Consecutivo", registro["id"].zfill(6)),
        ("Fecha de radicación", registro["fecha_radicacion"]),
        ("Fecha y hora de registro", registro["fecha_registro_sistema"]),
        ("Estado inicial", registro["estado_inicial"]),
        ("Estado actual", registro["estado_peticion"]),
        ("Fecha máxima de respuesta", registro["fecha_maxima_respuesta"])
    ])

    contenido += linea_titulo("DATOS DEL SOLICITANTE")
    contenido = agregar_campos(contenido, [
        ("Nombre completo", registro["nombre_completo"]),
        ("Documento", registro["tipo_documento"] + " " + registro["numero_documento"]),
        ("Teléfono", registro["telefono_contacto"] + " (" + registro["tipo_telefono"] + ")"),
        ("Correo electrónico", registro["correo_electronico"]),
        ("Dirección", registro["direccion"] or "N/A")
    ])

    contenido += linea_titulo("CLASIFICACIÓN")
    contenido = agregar_campos(contenido, [
        ("Tipo de solicitud", registro["tipo_solicitud"]),
        ("Canal de recepción", registro["canal_recepcion"]),
        ("Tipo de mascota", registro["tipo_mascota"]),
        ("Campus", registro["campus_relacionado"])
    ])

    contenido += linea_titulo("RESUMEN")
    contenido = agregar_campos(contenido, [
        ("Asunto", registro["asunto_titulo"])
    ])

    contenido += "+" + "-" * INTERIOR + "+\n"
    return contenido


def exportar_estadisticas(lineas):
    # Guarda las estadísticas en un archivo de texto dentro de data/.
    if not os.path.exists("data"):
        os.makedirs("data")
    ruta = "data/estadisticas.txt"
    archivo = open(ruta, "w", encoding="utf-8")
    for linea in lineas:
        archivo.write(linea + "\n")
    archivo.close()
    return ruta


def guardar_radicado(registro):
    if not os.path.exists("data/radicados"):
        os.makedirs("data/radicados")
    nombre = ARCHIVOS[registro["tipo_solicitud"]].split("/")[1].replace(".txt", "")
    ruta = "data/radicados/" + nombre + "_" + registro["id"].zfill(6) + ".txt"
    archivo = open(ruta, "w", encoding="utf-8")
    archivo.write(construir_radicado(registro))
    archivo.close()
    return ruta