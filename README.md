# 🐾 Gestión y Huellitas UdeA

![Gestión y Huellitas UdeA — proyecto en VS Code](images/gestion_huellitas_vscode.jpg)

[Ver logo institucional](images/logo_huellitas.svg)

**Gestor de PQRS para la atención veterinaria de perros y gatos en la Universidad de Antioquia.**

Proyecto integrador del curso Algoritmia y Programación, período 2026-2, desarrollado en Python para apoyar el registro, consulta y seguimiento de Peticiones, Quejas, Reclamos y Sugerencias (PQRS).

> **Estado: versión integrada en `main`.** El proyecto está organizado en módulos de sistema, validaciones, archivos y reportes. La integración continua ejecutó correctamente las 24 pruebas automatizadas (16 generales y 8 de aceptación) en Ubuntu y Windows con Python 3.12. La revisión manual final y el registro de sus evidencias se mantienen en el checklist de aceptación.

## Equipo de trabajo

| Integrante | Programa académico | Rol según el acta |
|---|---|---|
| José Miguel López Doria | Ingeniería Industrial — UdeA | Programador 1 |
| Juliana Rivera Sarge | Ingeniería Industrial — UdeA | Diseñadora 1 |
| Víctor Silgado | Ingeniería Industrial — UdeA | Diseñador 2 |
| Juan Pablo Quintero Gómez | Ingeniería Industrial — UdeA | Programador 2 |
| Sebastián Cardona | Ingeniería Industrial — UdeA | Diseñador e investigador |

## Descripción

El sistema gestiona PQRS recibidas por distintos canales. Cada tipo de solicitud mantiene un consecutivo independiente y almacena la información del solicitante, la petición, la mascota, el campus, el estado y las fechas de gestión.

El programa utiliza cuatro archivos planos independientes, genera comprobantes TXT y calcula indicadores de seguimiento.

## Funcionalidades disponibles

- Registro de PQRS con validaciones de datos.
- Consecutivo independiente para Peticiones, Quejas, Reclamos y Sugerencias.
- Consulta por tipo y consecutivo, además de listado general.
- Cambio de estado con el flujo Registrada → En proceso → Solucionada.
- Generación de radicados TXT con marco de 120 caracteres por línea.
- Promedio de días de respuesta y cinco estadísticas complementarias.
- Cuatro gráficas PNG: PQRS por tipo, estado, mes y campus.

La ejecución automatizada de estas funcionalidades está aprobada en GitHub Actions. La revisión manual final debe quedar documentada en `docs/pruebas_aceptacion.md`.

## Documentación

- [Reporte de visión](docs/reporte_vision.md)
- [Especificación de requisitos](docs/especificacion_requisitos.md)
- [Plan de proyecto](docs/plan_proyecto.md)
- [Plan de versionado](docs/plan_versionado.md)
- [Manual de usuario](docs/manual_de_usuario.md)
- [Matriz de cumplimiento de la rúbrica](docs/matriz_cumplimiento.md)
- [Acta única del equipo (PDF público, sin firmas ni identificaciones)](docs/actas/Acta_de_entendimiento_publica.pdf)
- [Algoritmo y diagramas de flujo](docs/algoritmo.md)
- [Checklist de pruebas de aceptación](docs/pruebas_aceptacion.md)

## Estructura del repositorio

```text
gestion_y_huellitas_udea/
├── src/       # Código fuente Python (main.py, sistema.py, validaciones.py, archivos.py y reportes.py)
├── tests/     # Pruebas automatizadas
├── docs/      # Documentación, actas y manual
├── images/    # Logo y recursos gráficos
├── data/      # Archivos planos generados localmente
├── reportes/  # Gráficas PNG generadas al solicitarlas
├── README.md
└── LICENSE
```

## Ejecución y pruebas

Desde la carpeta raíz del repositorio:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m src.main
```

La primera ejecución crea los cuatro archivos de datos si no existen. Los archivos de datos y radicados generados se excluyen del control de versiones para evitar publicar datos personales.

## Licencia

El proyecto se distribuye bajo la licencia **MIT**. Consulta el archivo [LICENSE](LICENSE).

## Contexto académico

- **Curso:** Algoritmia y Programación
- **Programa:** Ingeniería Industrial
- **Institución:** Universidad de Antioquia
- **Período:** 2026-2
- **Docente:** Julián Andrés Castillo
