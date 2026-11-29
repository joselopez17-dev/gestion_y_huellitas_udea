# 🐾 Gestión y Huellitas UdeA

![Gestión y Huellitas UdeA — proyecto en VS Code](images/gestion_huellitas_vscode.jpg)

[Ver logo institucional](images/logo_huellitas.svg)

**Gestor de PQRS para la atención veterinaria de perros y gatos en la Universidad de Antioquia.**

Proyecto integrador del curso Algoritmia y Programación, período 2026-2, desarrollado en Python para apoyar el registro, consulta y seguimiento de Peticiones, Quejas, Reclamos y Sugerencias (PQRS).

> **Estado: versión integrada en `main`; actualización documental y corrección local en revisión.** En la copia de trabajo de Windows se ejecutaron correctamente 26 pruebas automatizadas (26/26). La integración continua registrada anteriormente en GitHub Actions aprobó 24 pruebas en Ubuntu y Windows con Python 3.12. La corrección reciente del estado inicial del comprobante y la actualización documental aún deben integrarse mediante revisión en un Pull Request.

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

## Pruebas y verificación

### Pruebas automatizadas

- **Copia de trabajo local (Windows):** 26/26 pruebas aprobadas mediante `python -m unittest discover -s tests -v`.
- **Integración continua histórica en GitHub Actions:** 24/24 pruebas aprobadas en Ubuntu y Windows, Python 3.12, sobre el commit `661178d0d8a7a0c1529ff4223c2328fe3838f621`.
- La ejecución local de 26 pruebas corresponde a la versión de trabajo después de los últimos ajustes. No debe confundirse con el resultado histórico de CI, que todavía debe repetirse después de integrar los cambios.

### Pruebas manuales realizadas

En una sesión local de Windows se verificaron el registro de peticiones, la asignación consecutiva de identificadores, la consulta general, las transiciones de estado, las seis estadísticas, la generación de las cuatro gráficas, la creación de los cuatro archivos de datos y la generación de comprobantes. También se generó un nuevo comprobante que mostró el estado inicial `Registrada`.

El detalle, alcance y las verificaciones que siguen pendientes están en [Pruebas de aceptación](docs/pruebas_aceptacion.md). La aceptación manual completa del equipo aún no se declara finalizada.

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

La primera ejecución crea los cuatro archivos de datos si no existen. Los archivos de datos y radicados generados se excluyen del control de versiones para evitar publicar datos personales. Para las pruebas y capturas públicas deben utilizarse datos ficticios.

## Licencia

El proyecto se distribuye bajo la licencia **MIT**. Consulta el archivo [LICENSE](LICENSE).

## Contexto académico

- **Curso:** Algoritmia y Programación
- **Programa:** Ingeniería Industrial
- **Institución:** Universidad de Antioquia
- **Período:** 2026-2
- **Docente:** Julián Andrés Castillo
