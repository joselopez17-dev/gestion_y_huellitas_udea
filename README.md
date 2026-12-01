# 🐾 Gestión y Huellitas UdeA

![Gestión y Huellitas UdeA](images/gestion_huellitas_vscode.jpg)

[Ver logo institucional](images/logo_huellitas.svg)

**Programa de consola para registrar y consultar Peticiones, Quejas, Reclamos y Sugerencias (PQRS) relacionadas con la atención de perros y gatos.**

Proyecto académico del curso Algoritmia y Programación, Universidad de Antioquia, período 2026-2.

## Equipo de trabajo

| Integrante | Programa académico | Rol |
|---|---|---|
| José Miguel López Doria | Ingeniería Industrial — UdeA | Programador 1 |
| Juliana Rivera Sarge | Ingeniería Industrial — UdeA | Diseñadora 1 |
| Víctor Silgado | Ingeniería Industrial — UdeA | Diseñador 2 |
| Juan Pablo Quintero Gómez | Ingeniería Industrial — UdeA | Programador 2 |
| Sebastián Cardona | Ingeniería Industrial — UdeA | Diseñador e investigador |

## ¿Qué hace el programa?

El sistema permite:

1. Registrar una PQRS y guardar los datos ingresados.
2. Consultar solicitudes por tipo o consultar todas.
3. Cambiar el estado siguiendo el orden Registrada → En proceso → Solucionada.
4. Consultar seis estadísticas numéricas.
5. Salir del programa.

Cada tipo de solicitud guarda sus registros en un archivo de texto independiente dentro de `data/`. El sistema asigna consecutivos por tipo y genera un comprobante TXT.

## Estructura del código

- `src/main.py`: inicia el programa.
- `src/sistema.py`: muestra el menú, pide los datos y presenta resultados.
- `src/validaciones.py`: contiene funciones para validar los datos.
- `src/archivos.py`: guarda, consulta y actualiza archivos de texto.
- `src/reportes.py`: calcula las estadísticas.

El código principal utiliza funciones, variables, condicionales, ciclos, listas, diccionarios y archivos de texto. Se retiraron las clases, los objetos y las gráficas para mantener una implementación más sencilla y cercana a los temas básicos del curso.

## Ejecutar el programa

Desde la carpeta principal del repositorio:

```bash
python -m src.main
```

No se necesitan instalar librerías externas.

Para ejecutar las pruebas:

```bash
python -m unittest discover -s tests -v
```

## Archivos generados

La primera ejecución crea la carpeta `data/` y los archivos:

- `Peticion.txt`
- `Queja.txt`
- `Reclamo.txt`
- `Sugerencia.txt`

Los comprobantes se guardan en `data/radicados/`. Los archivos generados están excluidos del repositorio para evitar publicar datos personales. Utilice únicamente datos ficticios en pruebas y capturas.

## Documentación

- [Reporte de visión](docs/reporte_vision.md)
- [Especificación de requisitos](docs/especificacion_requisitos.md)
- [Plan de proyecto](docs/plan_proyecto.md)
- [Plan de versionado](docs/plan_versionado.md)
- [Manual de usuario](docs/manual_de_usuario.md)
- [Matriz de cumplimiento](docs/matriz_cumplimiento.md)
- [Acta pública del equipo](docs/actas/Acta_de_entendimiento_publica.pdf)
- [Algoritmo y diagrama de flujo](docs/algoritmo.md)
- [Pruebas de aceptación](docs/pruebas_aceptacion.md)

## Licencia

Licencia MIT. Consulta el archivo [LICENSE](LICENSE).

## Contexto académico

- **Curso:** Algoritmia y Programación
- **Programa:** Ingeniería Industrial
- **Institución:** Universidad de Antioquia
- **Período:** 2026-2
- **Docente:** Julián Andrés Castillo
