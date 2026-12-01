# Inicio del programa.

from .archivos import c_archivos
from .reportes import c_reportes
from .sistema import c_sistema


def main():
    archivos = c_archivos()
    reportes = c_reportes(archivos)
    sistema = c_sistema(archivos, reportes)
    sistema.ejecutar()


if __name__ == "__main__":
    main()
