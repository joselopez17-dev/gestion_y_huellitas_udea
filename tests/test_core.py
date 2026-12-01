"""Pruebas sencillas para las funciones principales."""

import os
import tempfile
import unittest
from datetime import date, timedelta

from src.validaciones import validar_nombre, validar_documento, validar_telefono, validar_correo, validar_fecha
from src.archivos import (
    preparar_archivos, guardar_pqrs, leer_registros, buscar_pqrs,
    actualizar_registro, construir_radicado, exportar_estadisticas
)
from src.reportes import calcular_estadisticas, texto_estadisticas


class PruebasBasicas(unittest.TestCase):
    def setUp(self):
        self.carpeta = tempfile.TemporaryDirectory()
        self.anterior = os.getcwd()
        os.chdir(self.carpeta.name)
        preparar_archivos()

    def tearDown(self):
        os.chdir(self.anterior)
        self.carpeta.cleanup()

    def datos(self, tipo="Petición", fecha=None):
        return {
            "nombre_completo": "Ana María Pérez",
            "tipo_documento": "CC",
            "numero_documento": "1037654321",
            "tipo_telefono": "Celular",
            "telefono_contacto": "3001234567",
            "correo_electronico": "ana@correo.com",
            "direccion": "",
            "tipo_solicitud": tipo,
            "fecha_radicacion": fecha or date.today().isoformat(),
            "canal_recepcion": "Presencial",
            "asunto_titulo": "Consulta veterinaria",
            "descripcion_detallada": "Solicito información sobre la atención veterinaria.",
            "tipo_mascota": "Perro",
            "campus_relacionado": "Campus Medellín - Ciudad Universitaria"
        }

    def test_validaciones(self):
        self.assertTrue(validar_nombre("Ana María Pérez"))
        self.assertFalse(validar_nombre("Ana123"))
        self.assertTrue(validar_documento("1037654321"))
        self.assertFalse(validar_documento("10A"))
        self.assertTrue(validar_telefono("3001234567"))
        self.assertFalse(validar_telefono("300123"))
        self.assertTrue(validar_correo("ana@correo.com"))
        self.assertFalse(validar_correo("ana-correo.com"))
        self.assertTrue(validar_fecha(date.today().isoformat()))
        fecha_futura = (date.today() + timedelta(days=1)).isoformat()
        self.assertFalse(validar_fecha(fecha_futura))

    def test_guardar_y_consultar(self):
        identificador = guardar_pqrs(self.datos())
        registro = buscar_pqrs("Petición", identificador)
        self.assertEqual(registro["id"], "1")
        self.assertEqual(registro["estado_peticion"], "Registrada")
        self.assertEqual(len(leer_registros("Petición")), 1)

    def test_consecutivos_independientes(self):
        guardar_pqrs(self.datos("Petición"))
        guardar_pqrs(self.datos("Queja"))
        self.assertEqual(buscar_pqrs("Petición", 1)["id"], "1")
        self.assertEqual(buscar_pqrs("Queja", 1)["id"], "1")

    def test_cambio_de_estado(self):
        guardar_pqrs(self.datos())
        self.assertFalse(actualizar_registro("Petición", 1, "Solucionada"))
        self.assertTrue(actualizar_registro("Petición", 1, "En proceso"))
        self.assertTrue(actualizar_registro("Petición", 1, "Solucionada"))
        registro = buscar_pqrs("Petición", 1)
        self.assertEqual(registro["estado_peticion"], "Solucionada")
        self.assertEqual(registro["fecha_respuesta"], date.today().isoformat())

    def test_estadisticas(self):
        guardar_pqrs(self.datos())
        datos = calcular_estadisticas()
        self.assertEqual(datos["tipos"]["Petición"], 1)
        self.assertEqual(datos["mascotas"]["Perro"], 1)
        self.assertEqual(datos["estados"]["Registrada"], 1)
        self.assertIsNone(datos["promedio"])

    def test_radicado_120_caracteres(self):
        guardar_pqrs(self.datos())
        radicado = construir_radicado(buscar_pqrs("Petición", 1))
        for linea in radicado.split("\n"):
            if linea != "":
                self.assertEqual(len(linea), 120)
        self.assertIn("3001234567 (Celular)", radicado)
        self.assertIn("N/A", radicado)
        self.assertNotIn("atención veterinaria", radicado)

    def test_radicado_con_texto_largo(self):
        datos = self.datos()
        datos["asunto_titulo"] = "Asunto muy largo " * 9
        guardar_pqrs(datos)
        radicado = construir_radicado(buscar_pqrs("Petición", 1))
        for linea in radicado.split("\n"):
            if linea != "":
                self.assertEqual(len(linea), 120)

    def test_antiguas_con_empate(self):
        guardar_pqrs(self.datos("Petición", "2026-01-10"))
        guardar_pqrs(self.datos("Queja", "2026-01-10"))
        guardar_pqrs(self.datos("Reclamo", "2026-02-10"))
        datos = calcular_estadisticas()
        self.assertEqual(len(datos["antiguas"]), 2)

    def test_exportar_estadisticas(self):
        guardar_pqrs(self.datos())
        lineas = texto_estadisticas(calcular_estadisticas())
        ruta = exportar_estadisticas(lineas)
        archivo = open(ruta, "r", encoding="utf-8")
        texto = archivo.read()
        archivo.close()
        self.assertIn("Cantidad por tipo", texto)


if __name__ == "__main__":
    unittest.main()