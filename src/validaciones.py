# Funciones sencillas para validar los datos.

from datetime import date


TIPOS_DOCUMENTO = ["CC", "TI", "CE", "PP", "NIT"]
TIPOS_TELEFONO = ["Celular", "Fijo", "Corporativo", "Otro"]
TIPOS_SOLICITUD = ["Petición", "Queja", "Reclamo", "Sugerencia"]
CANALES = ["Presencial", "Correo electrónico", "Página web", "Teléfono", "Redes sociales", "Otro"]
TIPOS_MASCOTA = ["Perro", "Gato"]
ESTADOS = ["Registrada", "En proceso", "Solucionada"]
CAMPUS = [
    "Campus Medellín - Ciudad Universitaria",
    "Campus Medellín - Ciudadela Robledo",
    "Campus en el Área de la salud",
    "Campus Medellín - Sede de Posgrado",
    "Campus Medellín - Edificio San Ignacio",
    "Campus Medellín - Antigua Escuela de Derecho",
    "Campus Medellín - Edificio Antioquia",
    "Campus Medellín - Casas Patrimoniales",
    "Campus Medellín - Edificio de Extensión"
]


def normalizar_opcion(valor):
    valor = valor.lower().strip().rstrip(".")
    valor = valor.replace("á", "a").replace("é", "e")
    valor = valor.replace("í", "i").replace("ó", "o")
    valor = valor.replace("ú", "u")
    return valor


def validar_opcion(valor, opciones):
    valor = normalizar_opcion(valor)

    for opcion in opciones:
        if valor == normalizar_opcion(opcion):
            return opcion

    if opciones == CAMPUS:
        if valor in ["ciudad universitaria", "campus central", "campus medellin"]:
            return CAMPUS[0]
        elif valor == "robledo":
            return CAMPUS[1]
        elif valor in ["area de la salud", "campus salud"]:
            return CAMPUS[2]
        elif valor == "sede de posgrado":
            return CAMPUS[3]
        elif valor == "san ignacio":
            return CAMPUS[4]
        elif valor == "antigua escuela de derecho":
            return CAMPUS[5]
        elif valor == "edificio antioquia":
            return CAMPUS[6]
        elif valor == "casas patrimoniales":
            return CAMPUS[7]
        elif valor == "edificio de extension":
            return CAMPUS[8]

    return ""


def validar_nombre(nombre):
    nombre = nombre.strip()
    if len(nombre) < 3 or len(nombre) > 100:
        return False
    for letra in nombre:
        if not (letra.isalpha() or letra in " -'"):
            return False
    return True


def validar_documento(numero):
    return numero.isdigit() and 3 <= len(numero) <= 15


def validar_telefono(telefono):
    return telefono.isdigit() and len(telefono) == 10


def validar_correo(correo):
    if correo.count("@") != 1 or " " in correo:
        return False
    partes = correo.split("@")
    if len(partes[0]) == 0 or "." not in partes[1]:
        return False
    if partes[1].startswith(".") or partes[1].endswith("."):
        return False
    return True


def validar_direccion(direccion):
    if direccion == "":
        return True
    return 5 <= len(direccion) <= 200


def validar_fecha(fecha):
    partes = fecha.split("-")
    if len(partes) != 3:
        return False
    if len(partes[0]) != 4 or len(partes[1]) != 2 or len(partes[2]) != 2:
        return False
    try:
        fecha_ingresada = date(int(partes[0]), int(partes[1]), int(partes[2]))
        return fecha_ingresada <= date.today()
    except ValueError:
        return False


def validar_asunto(asunto):
    return 5 <= len(asunto.strip()) <= 150


def validar_descripcion(descripcion):
    return 20 <= len(descripcion.strip()) <= 2000
