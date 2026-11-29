"""Pruebas de generación de gráficas estadísticas."""

import tempfile
import unittest
from datetime import date
from pathlib import Path

from src.archivos import c_archivos
from src.reportes import c_reportes


class TestGraficasEstadisticas(unittest.TestCase):
    def setUp(self):
        self.temporal = tempfile.TemporaryDirectory()
        self.gestor = c_archivos(Path(self.temporal.name))
        self.reportes = c_reportes(self.gestor)

    def tearDown(self):
        self.temporal.cleanup()

    def test_genera_las_cuatro_graficas_con_datos(self):
        datos = {
            "nombre_completo": "Juan David Pérez Gómez",
            "tipo_documento": "CC",
            "numero_documento": "1037654321",
            "tipo_telefono": "Celular",
            "telefono_contacto": "3001234567",
            "correo_electronico": "usuario@correo.com",
            "direccion": "",
            "tipo_solicitud": "Petición",
            "fecha_radicacion": date.today().isoformat(),
            "canal_recepcion": "Presencial",
            "asunto_titulo": "Atención veterinaria",
            "descripcion_detallada": (
                "Solicito información sobre la atención veterinaria para mi mascota."
            ),
            "tipo_mascota": "Perro",
            "campus_relacionado": "Campus Medellín - Ciudad Universitaria",
        }
        self.gestor.guardar_pqrs(datos)
        rutas = self.reportes.generar_graficas(Path(self.temporal.name) / "graficas")

        esperadas = {
            "pqrs_por_tipo.png",
            "pqrs_por_estado.png",
            "pqrs_por_mes.png",
            "pqrs_por_campus.png",
        }
        self.assertEqual(set(rutas), esperadas)
        for ruta in rutas.values():
            self.assertTrue(ruta.is_file())
            self.assertGreater(ruta.stat().st_size, 0)

    def test_genera_graficas_aunque_no_haya_registros(self):
        rutas = self.reportes.generar_graficas(Path(self.temporal.name) / "vacias")
        self.assertEqual(len(rutas), 4)
        self.assertTrue(all(ruta.is_file() for ruta in rutas.values()))


if __name__ == "__main__":
    unittest.main()
