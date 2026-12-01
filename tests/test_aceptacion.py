"""Prueba sencilla del registro desde el menú."""

import os
import tempfile
import unittest
from datetime import date
from unittest.mock import patch

from src.sistema import registrar_pqrs
from src.archivos import buscar_pqrs


class PruebaRegistro(unittest.TestCase):
    def test_registro_completo(self):
        carpeta = tempfile.TemporaryDirectory()
        anterior = os.getcwd()
        os.chdir(carpeta.name)
        entradas = [
            "Ana María Pérez", "CC", "1037654321", "Celular", "3001234567",
            "ana@correo.com", "", "Petición", date.today().isoformat(), "Presencial",
            "Consulta veterinaria",
            "Solicito información sobre la atención veterinaria de mi mascota.",
            "Perro", "Campus Medellín - Ciudad Universitaria"
        ]
        try:
            with patch("builtins.input", side_effect=entradas):
                with patch("builtins.print"):
                    registrar_pqrs()
            registro = buscar_pqrs("Petición", 1)
            self.assertIsNotNone(registro)
            self.assertEqual(registro["estado_peticion"], "Registrada")
            self.assertTrue(os.path.exists("data/radicados/Peticion_000001.txt"))
        finally:
            os.chdir(anterior)
            carpeta.cleanup()


if __name__ == "__main__":
    unittest.main()
