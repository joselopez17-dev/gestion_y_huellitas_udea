# Validaciones de los datos ingresados por el usuario.

from datetime import date


class c_validaciones:
    TIPOS_DOCUMENTO = ("CC", "TI", "CE", "PP", "NIT")
    TIPOS_TELEFONO = ("Celular", "Fijo", "Corporativo", "Otro")
    TIPOS_SOLICITUD = ("Petición", "Queja", "Reclamo", "Sugerencia")
    CANALES_RECEPCION = (
        "Presencial", "Correo electrónico", "Página web",
        "Teléfono", "Redes sociales", "Otro"
    )
    TIPOS_MASCOTA = ("Perro", "Gato")
    ESTADOS = ("Registrada", "En proceso", "Solucionada")
    CAMPUS = (
        "Campus Medellín - Ciudad Universitaria",
        "Campus Medellín - Ciudadela Robledo",
        "Campus en el Área de la salud",
        "Campus Medellín - Sede de Posgrado",
        "Campus Medellín - Edificio San Ignacio",
        "Campus Medellín - Antigua Escuela de Derecho",
        "Campus Medellín - Edificio Antioquia",
        "Campus Medellín - Casas Patrimoniales",
        "Campus Medellín - Edificio de Extensión",
    )

    @staticmethod
    def _clave(valor):
        texto = str(valor or "").strip().lower()
        cambios = {
            "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u",
            "ü": "u", "ñ": "n"
        }
        for letra in cambios:
            texto = texto.replace(letra, cambios[letra])
        return " ".join(texto.split())

    @classmethod
    def obtener_opcion(cls, valor, opciones):
        clave = cls._clave(valor)
        for opcion in opciones:
            if cls._clave(opcion) == clave:
                return opcion

        if tuple(opciones) == cls.CAMPUS:
            alias = {
                "campus central": cls.CAMPUS[0],
                "campus principal": cls.CAMPUS[0],
                "ciudad universitaria": cls.CAMPUS[0],
                "medellin ciudad universitaria": cls.CAMPUS[0],
                "campus medellin ciudad universitaria": cls.CAMPUS[0],
                "robledo": cls.CAMPUS[1],
                "ciudadela robledo": cls.CAMPUS[1],
                "campus robledo": cls.CAMPUS[1],
                "area de la salud": cls.CAMPUS[2],
                "campus area de la salud": cls.CAMPUS[2],
                "sede de posgrado": cls.CAMPUS[3],
                "san ignacio": cls.CAMPUS[4],
                "edificio san ignacio": cls.CAMPUS[4],
                "antigua escuela de derecho": cls.CAMPUS[5],
                "edificio antioquia": cls.CAMPUS[6],
                "casas patrimoniales": cls.CAMPUS[7],
                "edificio de extension": cls.CAMPUS[8],
            }
            return alias.get(clave)
        return None

    @classmethod
    def validar_nombre(cls, nombre):
        if not isinstance(nombre, str):
            return False
        nombre = nombre.strip()
        if len(nombre) < 3 or len(nombre) > 100:
            return False
        for palabra in nombre.replace("-", " ").replace("'", " ").split():
            if not palabra.isalpha():
                return False
        return True

    @staticmethod
    def validar_identificador(valor):
        return valor.isdigit() and int(valor) > 0

    @classmethod
    def validar_tipo_documento(cls, tipo):
        return cls.obtener_opcion(str(tipo).upper(), cls.TIPOS_DOCUMENTO) is not None

    @staticmethod
    def validar_numero_documento(numero):
        numero = str(numero or "").strip()
        return numero.isdigit() and 3 <= len(numero) <= 15 and numero.isascii()

    @classmethod
    def validar_tipo_telefono(cls, tipo):
        return cls.obtener_opcion(tipo, cls.TIPOS_TELEFONO) is not None

    @staticmethod
    def validar_telefono(telefono, tipo=None):
        telefono = str(telefono or "").strip()
        return telefono.isdigit() and len(telefono) == 10 and telefono.isascii()

    @staticmethod
    def validar_correo(correo):
        if not isinstance(correo, str):
            return False
        correo = correo.strip()
        if correo.count("@") != 1 or " " in correo or len(correo) > 254:
            return False
        usuario, dominio = correo.split("@")
        if not usuario or not dominio or "." not in dominio:
            return False
        if dominio.startswith(".") or dominio.endswith(".") or ".." in correo:
            return False
        return True

    @classmethod
    def validar_direccion(cls, direccion):
        if direccion is None or not str(direccion).strip():
            return True
        direccion = str(direccion).strip()
        if len(direccion) < 5 or len(direccion) > 200:
            return False
        permitidos = " .,;:!?¡¿()' #/-"
        for caracter in direccion:
            if not (caracter.isalnum() or caracter in permitidos):
                return False
        return True

    @classmethod
    def validar_tipo_solicitud(cls, tipo):
        return cls.obtener_opcion(tipo, cls.TIPOS_SOLICITUD) is not None

    @staticmethod
    def validar_fecha_radicacion(fecha):
        try:
            fecha_valida = date.fromisoformat(str(fecha).strip())
            return fecha_valida <= date.today()
        except (TypeError, ValueError):
            return False

    @classmethod
    def validar_canal(cls, canal):
        return cls.obtener_opcion(canal, cls.CANALES_RECEPCION) is not None

    @staticmethod
    def validar_asunto(asunto):
        if not isinstance(asunto, str):
            return False
        asunto = asunto.strip()
        if len(asunto) < 5 or len(asunto) > 150:
            return False
        permitidos = " .,;:!?¡¿()'\\"#/-"
        for caracter in asunto:
            if not (caracter.isalnum() or caracter in permitidos):
                return False
        return True

    @staticmethod
    def validar_descripcion(descripcion):
        descripcion = str(descripcion or "").strip()
        return 20 <= len(descripcion) <= 2000

    @classmethod
    def validar_tipo_mascota(cls, mascota):
        return cls.obtener_opcion(mascota, cls.TIPOS_MASCOTA) is not None

    @classmethod
    def validar_campus(cls, campus):
        return cls.obtener_opcion(campus, cls.CAMPUS) is not None

    @classmethod
    def validar_estado(cls, estado):
        return cls.obtener_opcion(estado, cls.ESTADOS) is not None


validar_nombre = c_validaciones.validar_nombre
validar_tipo_documento = c_validaciones.validar_tipo_documento
validar_numero_documento = c_validaciones.validar_numero_documento
validar_tipo_telefono = c_validaciones.validar_tipo_telefono
validar_telefono = c_validaciones.validar_telefono
validar_correo = c_validaciones.validar_correo
validar_direccion = c_validaciones.validar_direccion
validar_tipo_solicitud = c_validaciones.validar_tipo_solicitud
validar_fecha_radicacion = c_validaciones.validar_fecha_radicacion
validar_canal = c_validaciones.validar_canal
validar_asunto = c_validaciones.validar_asunto
validar_descripcion = c_validaciones.validar_descripcion
validar_tipo_mascota = c_validaciones.validar_tipo_mascota
validar_campus = c_validaciones.validar_campus
validar_estado = c_validaciones.validar_estado
