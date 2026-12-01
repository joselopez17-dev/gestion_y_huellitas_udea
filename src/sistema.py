# Menú principal e interacción con el usuario.

from .validaciones import (
    TIPOS_DOCUMENTO, TIPOS_TELEFONO, TIPOS_SOLICITUD, CANALES,
    TIPOS_MASCOTA, CAMPUS, validar_opcion, validar_nombre,
    validar_documento, validar_telefono, validar_correo,
    validar_direccion, validar_fecha, validar_asunto,
    validar_descripcion
)
from .archivos import (
    ARCHIVOS, preparar_archivos, guardar_pqrs, leer_registros,
    obtener_todos, buscar_pqrs, actualizar_registro, guardar_radicado
)
from .reportes import calcular_estadisticas


def pedir_opcion(mensaje, opciones):
    while True:
        valor = input(mensaje).strip()
        opcion = validar_opcion(valor, opciones)
        if opcion != "":
            return opcion
        print("Opción no válida. Intente nuevamente.")


def pedir_nombre():
    while True:
        valor = input("Nombre completo: ").strip()
        if validar_nombre(valor):
            return valor
        print("Escriba un nombre de 3 a 100 letras.")


def pedir_documento():
    tipo = pedir_opcion("Tipo de documento (CC, TI, CE, PP, NIT): ", TIPOS_DOCUMENTO)
    while True:
        numero = input("Número de documento: ").strip()
        if validar_documento(numero):
            return tipo, numero
        print("El documento debe tener entre 3 y 15 números.")


def pedir_telefono():
    tipo = pedir_opcion("Tipo de teléfono (Celular, Fijo, Corporativo, Otro): ", TIPOS_TELEFONO)
    while True:
        numero = input("Teléfono de 10 dígitos: ").strip()
        if validar_telefono(numero):
            return tipo, numero
        print("El teléfono debe tener exactamente 10 números.")


def pedir_correo():
    while True:
        correo = input("Correo electrónico: ").strip()
        if validar_correo(correo):
            return correo
        print("Escriba un correo válido.")


def pedir_direccion():
    while True:
        direccion = input("Dirección (opcional): ").strip()
        if validar_direccion(direccion):
            return direccion
        print("La dirección debe tener entre 5 y 200 caracteres.")


def pedir_fecha():
    while True:
        fecha = input("Fecha de radicación (AAAA-MM-DD): ").strip()
        if validar_fecha(fecha):
            return fecha
        print("Escriba una fecha válida que no sea futura.")


def pedir_asunto():
    while True:
        asunto = input("Asunto (5 a 150 caracteres): ").strip()
        if validar_asunto(asunto):
            return asunto
        print("El asunto debe tener entre 5 y 150 caracteres.")


def pedir_descripcion():
    while True:
        descripcion = input("Descripción (20 a 2000 caracteres): ").strip()
        if validar_descripcion(descripcion):
            return descripcion
        print("La descripción debe tener entre 20 y 2000 caracteres.")


def registrar_pqrs():
    print("\nREGISTRO DE NUEVA PQRS")
    datos = {}

    datos["nombre_completo"] = pedir_nombre()
    datos["tipo_documento"], datos["numero_documento"] = pedir_documento()
    datos["tipo_telefono"], datos["telefono_contacto"] = pedir_telefono()
    datos["correo_electronico"] = pedir_correo()
    datos["direccion"] = pedir_direccion()
    datos["tipo_solicitud"] = pedir_opcion("Tipo de solicitud (Petición, Queja, Reclamo, Sugerencia): ", TIPOS_SOLICITUD)
    datos["fecha_radicacion"] = pedir_fecha()
    datos["canal_recepcion"] = pedir_opcion("Canal (Presencial, Correo electrónico, Página web, Teléfono, Redes sociales, Otro): ", CANALES)
    datos["asunto_titulo"] = pedir_asunto()
    datos["descripcion_detallada"] = pedir_descripcion()
    datos["tipo_mascota"] = pedir_opcion("Tipo de mascota (Perro o Gato): ", TIPOS_MASCOTA)
    datos["campus_relacionado"] = pedir_opcion("Campus (puede escribir el nombre corto o completo): ", CAMPUS)

    identificador = guardar_pqrs(datos)
    registro = buscar_pqrs(datos["tipo_solicitud"], identificador)
    ruta = guardar_radicado(registro)

    print("\nPQRS registrada correctamente.")
    print("Consecutivo:", identificador)
    print("Fecha máxima de respuesta:", registro["fecha_maxima_respuesta"])
    print("Comprobante guardado en:", ruta)


def mostrar_registros(registros):
    if len(registros) == 0:
        print("No hay registros.")
    else:
        print("\nLISTADO DE PQRS")
        for registro in registros:
            print(
                "ID:", registro["id"],
                "| Tipo:", registro["tipo_solicitud"],
                "| Estado:", registro["estado_peticion"],
                "| Fecha:", registro["fecha_radicacion"],
                "| Asunto:", registro["asunto_titulo"]
            )


def consultar_pqrs():
    tipo = pedir_opcion("Tipo de PQRS (Petición, Queja, Reclamo, Sugerencia, Todas): ",
                        TIPOS_SOLICITUD + ["Todas"])
    if tipo == "Todas":
        registros = obtener_todos()
    else:
        registros = leer_registros(tipo)

    mostrar_registros(registros)
    if len(registros) == 0:
        return

    if tipo == "Todas":
        tipo = pedir_opcion("Escriba el tipo de la solicitud que desea abrir: ", TIPOS_SOLICITUD)

    identificador = input("Consecutivo que desea consultar: ").strip()
    if not identificador.isdigit():
        print("El consecutivo debe ser numérico.")
        return

    registro = buscar_pqrs(tipo, identificador)
    if registro is None:
        print("No se encontró la solicitud.")
    else:
        ruta = guardar_radicado(registro)
        print("Comprobante guardado en:", ruta)


def cambiar_estado():
    tipo = pedir_opcion("Tipo de PQRS: ", TIPOS_SOLICITUD)
    identificador = input("Consecutivo: ").strip()
    if not identificador.isdigit():
        print("El consecutivo debe ser numérico.")
        return

    registro = buscar_pqrs(tipo, identificador)
    if registro is None:
        print("No se encontró la solicitud.")
        return

    print("Estado actual:", registro["estado_peticion"])
    nuevo_estado = pedir_opcion("Nuevo estado (En proceso o Solucionada): ",
                                ["En proceso", "Solucionada"])
    if registro["estado_peticion"] == "Registrada" and nuevo_estado == "Solucionada":
        print("Primero debe cambiar el estado a En proceso.")
        return

    actualizado = actualizar_registro(tipo, identificador, nuevo_estado)
    if actualizado:
        print("Estado actualizado correctamente.")
    else:
        print("Ese cambio de estado no está permitido.")


def mostrar_estadisticas():
    datos = calcular_estadisticas()
    print("\nESTADÍSTICAS")
    if datos["promedio"] is None:
        print("No hay PQRS solucionadas para calcular el promedio.")
    else:
        print("Promedio de días de respuesta:", datos["promedio"])
    print("\nCantidad por tipo:")
    for tipo in datos["tipos"]:
        print(tipo, ":", datos["tipos"][tipo])
    print("\nCantidad por mascota:")
    for mascota in datos["mascotas"]:
        print(mascota, ":", datos["mascotas"][mascota])
    print("\nCantidad por estado:")
    for estado in datos["estados"]:
        print(estado, ":", datos["estados"][estado])

    antigua = datos["antigua"]
    if antigua is None:
        print("\nNo hay PQRS activas.")
    else:
        print("\nPQRS activa más antigua:", antigua["tipo_solicitud"],
              antigua["id"], antigua["fecha_radicacion"])

    print("\nPQRS vencidas o próximas a vencer:")
    if len(datos["proximas"]) == 0:
        print("No hay PQRS próximas a vencer.")
    else:
        for registro, dias in datos["proximas"]:
            print(registro["tipo_solicitud"], registro["id"],
                  "- días restantes:", dias)


def mostrar_menu():
    preparar_archivos()
    while True:
        print("\n==============================")
        print("GESTIÓN Y HUELLITAS UDEA")
        print("==============================")
        print("1. Registrar PQRS")
        print("2. Consultar PQRS")
        print("3. Cambiar estado de PQRS")
        print("4. Ver estadísticas")
        print("5. Salir")

        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            registrar_pqrs()
        elif opcion == "2":
            consultar_pqrs()
        elif opcion == "3":
            cambiar_estado()
        elif opcion == "4":
            mostrar_estadisticas()
        elif opcion == "5":
            print("Gracias por utilizar el sistema.")
            break
        else:
            print("Opción no válida.")
