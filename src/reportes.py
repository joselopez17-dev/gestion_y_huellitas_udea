# Cálculo de estadísticas y generación de gráficas.

from collections import Counter
from datetime import date
from pathlib import Path

try:
    from .archivos import c_archivos
except ImportError:
    from archivos import c_archivos


class c_reportes:

    def __init__(self, gestor_archivos=None):
        self.gestor_archivos = gestor_archivos or c_archivos()

    def _registros(self):
        return self.gestor_archivos.obtener_todos()

    def calcular_promedio_dias_respuesta(self):
        dias = [
            (date.fromisoformat(registro["fecha_respuesta"])
             - date.fromisoformat(registro["fecha_radicacion"])).days
            for registro in self._registros()
            if registro.get("estado_peticion") == "Solucionada"
            and registro.get("fecha_respuesta")
            and registro.get("fecha_radicacion")
        ]
        return round(sum(dias) / len(dias)) if dias else None

    def cantidad_por_tipo_solicitud(self):
        registros = self._registros()
        tipos = ("Petición", "Queja", "Reclamo", "Sugerencia")
        return {
            tipo: sum(1 for registro in registros if registro.get("tipo_solicitud") == tipo)
            for tipo in tipos
        }

    def cantidad_por_tipo_mascota(self):
        registros = self._registros()
        return {
            mascota: sum(1 for registro in registros if registro.get("tipo_mascota") == mascota)
            for mascota in ("Perro", "Gato")
        }

    def cantidad_por_estado(self):
        registros = self._registros()
        estados = ("Registrada", "En proceso", "Solucionada")
        return {
            estado: sum(1 for registro in registros if registro.get("estado_peticion") == estado)
            for estado in estados
        }

    def pqrs_mas_antigua_activa(self):
        activas = [
            registro for registro in self._registros()
            if registro.get("estado_peticion") != "Solucionada"
            and registro.get("fecha_radicacion")
        ]
        return min(activas, key=lambda registro: registro["fecha_radicacion"]) if activas else None

    def pqrs_proximas_a_vencer(self, dias=5):
        hoy = date.today()
        proximas = []
        for registro in self._registros():
            if registro.get("estado_peticion") == "Solucionada":
                continue
            fecha_limite = registro.get("fecha_maxima_respuesta")
            if not fecha_limite:
                continue
            restantes = (date.fromisoformat(fecha_limite) - hoy).days
            if restantes <= dias:
                copia = dict(registro)
                copia["dias_restantes"] = restantes
                proximas.append(copia)
        return sorted(proximas, key=lambda registro: registro["dias_restantes"])

    def resumen_estadistico(self):
        proximas = self.pqrs_proximas_a_vencer()
        return {
            "promedio_dias_respuesta": self.calcular_promedio_dias_respuesta(),
            "por_tipo_solicitud": self.cantidad_por_tipo_solicitud(),
            "por_tipo_mascota": self.cantidad_por_tipo_mascota(),
            "por_estado": self.cantidad_por_estado(),
            "mas_antigua_activa": self.pqrs_mas_antigua_activa(),
            "proximas_a_vencer": proximas,
        }

    def generar_graficas(self, carpeta_salida=None):
        """Genera cuatro gráficas PNG y devuelve sus rutas por categoría."""
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
        except ImportError as error:
            raise RuntimeError(
                "Para generar gráficas instale las dependencias con "
                "'python -m pip install -r requirements.txt'."
            ) from error

        destino = Path(carpeta_salida) if carpeta_salida else (
            Path(__file__).resolve().parents[1] / "reportes"
        )
        destino.mkdir(parents=True, exist_ok=True)
        registros = self._registros()
        rutas = {}

        def guardar_barras(nombre, titulo, etiquetas, valores, eje_x):
            figura, eje = plt.subplots(figsize=(9, 5))
            if any(valores):
                barras = eje.bar(etiquetas, valores)
                eje.bar_label(barras, padding=3)
                eje.set_ylabel("Cantidad de PQRS")
                eje.set_xlabel(eje_x)
                eje.tick_params(axis="x", rotation=25)
                eje.set_ylim(bottom=0, top=max(valores) * 1.18 + 0.5)
            else:
                eje.text(0.5, 0.5, "Sin datos para representar",
                         ha="center", va="center", transform=eje.transAxes)
                eje.set_axis_off()
            eje.set_title(titulo)
            figura.tight_layout()
            ruta = destino / nombre
            figura.savefig(ruta, dpi=150, bbox_inches="tight")
            plt.close(figura)
            rutas[nombre] = ruta

        por_tipo = self.cantidad_por_tipo_solicitud()
        guardar_barras(
            "pqrs_por_tipo.png", "PQRS por tipo",
            list(por_tipo), list(por_tipo.values()), "Tipo de solicitud"
        )

        por_estado = self.cantidad_por_estado()
        figura, eje = plt.subplots(figsize=(7, 5))
        etiquetas_estado = [k for k, v in por_estado.items() if v > 0]
        valores_estado = [v for v in por_estado.values() if v > 0]
        if valores_estado:
            eje.pie(valores_estado, labels=etiquetas_estado, autopct="%1.1f%%",
                    startangle=90)
            eje.axis("equal")
        else:
            eje.text(0.5, 0.5, "Sin datos para representar",
                     ha="center", va="center", transform=eje.transAxes)
            eje.set_axis_off()
        eje.set_title("Distribución de PQRS por estado")
        figura.tight_layout()
        ruta = destino / "pqrs_por_estado.png"
        figura.savefig(ruta, dpi=150, bbox_inches="tight")
        plt.close(figura)
        rutas[ruta.name] = ruta

        meses = Counter()
        for registro in registros:
            fecha = registro.get("fecha_radicacion")
            if fecha:
                try:
                    meses[date.fromisoformat(fecha).strftime("%Y-%m")] += 1
                except ValueError:
                    continue
        meses_ordenados = sorted(meses.items())
        guardar_barras(
            "pqrs_por_mes.png", "PQRS recibidas por mes",
            [mes for mes, _ in meses_ordenados],
            [cantidad for _, cantidad in meses_ordenados], "Mes (AAAA-MM)"
        )

        campus = Counter(
            registro.get("campus_relacionado", "Sin campus")
            for registro in registros
        )
        campus_ordenados = sorted(campus.items(), key=lambda elemento: elemento[1],
                                  reverse=True)
        guardar_barras(
            "pqrs_por_campus.png", "PQRS por campus",
            [nombre for nombre, _ in campus_ordenados],
            [cantidad for _, cantidad in campus_ordenados], "Campus"
        )
        return rutas
