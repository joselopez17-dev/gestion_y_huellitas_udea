# Matriz de cumplimiento de la rúbrica

Esta matriz contrasta los criterios de la guía del proyecto con los archivos y el funcionamiento documentado del repositorio. Se actualiza con la evidencia disponible hasta el 29 de noviembre de 2026, incluida la ejecución local de 26 pruebas automatizadas y las pruebas manuales realizadas en Windows.

**Estados:** Cumple = existe evidencia verificable; Parcial = hay evidencia, pero falta una parte o una confirmación; Pendiente = requiere una acción o evidencia aún no registrada. Las pruebas locales no se presentan como resultados de GitHub Actions.

## 1. Entregables documentales

| N.º | Criterio de la guía | Evidencia | Estado |
|---:|---|---|---|
| 1 | Integrantes del equipo | Cinco integrantes, programa académico y roles en `README.md` | Cumple |
| 2 | Programa académico, habilidades y fortalezas | Los programas y roles están en el README. Según lo informado por el usuario, las habilidades y fortalezas se encuentran en las actas entregadas al profesor; la copia pública omite información privada. | Cumple según confirmación del equipo |
| 3 | Nombre, descripción e imagen representativa | Nombre, descripción, logo e imagen del proyecto en `README.md` y `images/` | Cumple |
| 4 | Licencia | Archivo `LICENSE` con licencia MIT | Cumple |
| 5 | Reporte de visión | `docs/reporte_vision.md` | Cumple como entregable presente; revisar con el equipo antes de sustentar |
| 6 | Requisitos funcionales y no funcionales | `docs/especificacion_requisitos.md` | Cumple como entregable presente |
| 7 | Plan de proyecto, cronograma/Gantt y presupuesto | `docs/plan_proyecto.md`; estimación de 50 horas, presupuesto y cronograma | Parcial: el plan y el presupuesto están documentados; faltan horas reales por integrante si la guía exige reportarlas. No se inventan horas. |
| 8 | Plan de versionado y avance en días | `docs/plan_versionado.md`; convención, hitos y días planificados | Cumple en cuanto a la planificación. El equipo indicó que el profesor permite fechas ficticias en el plan; no se exige reemplazarlas por fechas reales. La etiqueta formal v1.0.0 sigue pendiente de aprobación. |
| 9 | Código fuente dentro de `src/` | `main.py`, `sistema.py`, `validaciones.py`, `archivos.py`, `reportes.py` | Cumple |
| 10 | Manual de usuario dentro de `docs/` | `docs/manual_de_usuario.md` y `docs/pruebas_aceptacion.md` | Parcial: manual presente; la aceptación manual del equipo aún no está completa. |
| 11 | Repositorio con carpetas requeridas | `src/`, `docs/`, `images/`, `data/`; además `tests/` | Cumple |
| 12 | Sustentación: programa ejecutable y dominio del código | Programa ejecutado localmente y pruebas automatizadas aprobadas; preparación oral corresponde al equipo | Parcial: falta registrar el ensayo y la aceptación final del equipo. |
| 13 | Fechas y entregas de la guía | Documentos de proyecto y versionado presentes; cronograma ficticio aceptado por el profesor, según el equipo | Cumple en cuanto al cronograma documentado; conservar evidencia de las entregas realizadas. |

## 2. Acta del equipo

El repositorio contiene una copia pública del acta combinada en `docs/actas/Acta_de_entendimiento_publica.pdf`. Según lo informado por el equipo, los originales firmados ya fueron enviados al profesor. La copia pública se conserva sin firmas manuscritas ni números de identificación; no se deben publicar los originales privados.

| Componente | Evidencia | Estado |
|---|---|---|
| Entendimiento | Objetivos comunes y expectativas del equipo | Cumple |
| Colaboración | Acuerdos de trabajo, comunicación y resolución de conflictos | Cumple |
| Responsabilidad | Distribución de responsabilidades y compromisos | Cumple |
| Firmas y entrega al docente | Originales firmados enviados al profesor, según confirmación del usuario; copia pública sin datos sensibles | Cumple según confirmación del equipo |
| Seguimiento de reuniones | El acta registra la reunión inicial del 22/08/2026 | Parcial: no se adjuntan actas de reuniones posteriores |

## 3. Requisitos funcionales del programa

| Criterio | Evidencia en el código y pruebas | Estado |
|---|---|---|
| Menú de cinco opciones | `src/sistema.py`; prueba automatizada y ejecución manual | Cumple |
| Registro y validación de datos | `src/sistema.py`, `src/validaciones.py`; pruebas automatizadas | Cumple en pruebas automatizadas; faltan algunas comprobaciones manuales |
| Cuatro archivos planos independientes | `src/archivos.py`; los cuatro archivos se observaron en `data/` | Cumple |
| Consecutivo independiente por tipo | Cálculo del siguiente ID dentro del archivo de cada tipo y pruebas automatizadas | Cumple |
| Fecha máxima de respuesta de 30 días calendario | Cálculo desde la fecha de radicación; verificado manualmente | Cumple |
| Estado inicial y transiciones | Registrada → En proceso → Solucionada; transiciones verificadas manualmente y por pruebas | Cumple |
| Consulta por tipo y consecutivo | Pruebas automatizadas; se consultaron registros de las cuatro categorías y se revisaron comprobantes por tipo | Cumple para los tipos comprobados manualmente |
| Radicado TXT de 120 caracteres | Generador con aserción de ancho; pruebas automatizadas; comprobantes manuales revisados | Cumple para la generación probada |
| Estado inicial en el comprobante | PR #6 integrado en `main`; nuevos comprobantes de Petición, Queja, Reclamo y Sugerencia muestran `Registrada`; GitHub Actions del commit del PR aprobó | Cumple |
| Estadística obligatoria y cinco adicionales | Seis indicadores en `src/reportes.py`; consulta manual y pruebas automatizadas | Cumple |
| Visualizaciones | La guía no las exige; se retiraron para mantener el programa centrado en la consola y las seis estadísticas | No aplica |

## 4. Criterios de programación

| Criterio | Evidencia | Estado |
|---|---|---|
| Clases y objetos | `c_sistema`, `c_validaciones`, `c_archivos`, `c_reportes` | Cumple |
| Comprensión de listas | Usada en almacenamiento y reportes | Cumple |
| Modularización | Módulos separados para interacción, validación, persistencia y reportes | Cumple |
| Prefijo `c_` para clases con nombre asociado al archivo | Las clases de los módulos principales usan el prefijo. `src/main.py` es el punto de entrada y define la función `main()`, no una clase `c_main`. | Parcial / confirmar interpretación con el profesor |
| Comentarios del código con múltiples adjetivos para cada elemento | La redacción de este criterio en la guía es ambigua; debe confirmarse con el profesor qué comentarios espera exactamente. | Parcial / confirmar interpretación con el profesor |
| Pruebas automatizadas locales | `tests/test_core.py`, `tests/test_aceptacion.py`; salida local compartida de una versión anterior | Cumple: 26/26 en Windows el 29/11/2026 |
| Integración continua | Ejecución histórica de GitHub Actions | Cumple para la versión anterior: 24/24 en Ubuntu y Windows, Python 3.12. Repetir CI tras integrar los últimos cambios. |
| Protección de datos generados | `.gitignore` excluye datos y radicados locales | Cumple |

## 5. Evidencia de integración y pruebas

La integración histórica de `desarrollo` en `main` se realizó mediante el pull request [#1](https://github.com/joselopez17-dev/gestion_y_huellitas_udea/pull/1), con commit integrado `661178d0d8a7a0c1529ff4223c2328fe3838f621`.

La ejecución de GitHub Actions asociada a `main` terminó correctamente el 28 de noviembre de 2026 (hora de Colombia). Los dos trabajos finalizaron con éxito:

- Ubuntu: aprobado.
- Windows: aprobado.
- Python: 3.12.
- Resultado: 24 pruebas aprobadas (16 generales y 8 de aceptación).

[Consultar ejecución histórica de GitHub Actions](https://github.com/joselopez17-dev/gestion_y_huellitas_udea/actions/runs/46224267761).

El 29 de noviembre de 2026, en una copia de trabajo local con Windows, se ejecutó `python -m unittest discover -s tests -v` y se obtuvieron **26/26 pruebas aprobadas**, en una versión anterior del proyecto. Esta salida no corresponde a GitHub Actions y no identifica el commit local. Después de retirar las gráficas, se debe ejecutar nuevamente la suite actual.

En la sesión manual se verificaron el registro y los comprobantes de los cuatro tipos (Petición, Queja, Reclamo y Sugerencia), consecutivos independientes, consulta general, transiciones de estado, estadísticas y existencia de los cuatro archivos de datos. Los comprobantes nuevos revisados mostraron `Registrada` como estado inicial.

El detalle y el alcance de cada prueba están en `docs/pruebas_aceptacion.md`. La prueba manual de registro y comprobante para los cuatro tipos está completada; la aceptación global del equipo todavía requiere cerrar otras validaciones y la preparación de sustentación.

## 6. Pendientes para cerrar la evaluación

1. Repetir localmente la suite completa en la versión actual de `main` y guardar la salida de las pruebas.
2. Completar las validaciones manuales de límites de nombre, documento, teléfono, correo, asunto y descripción.
3. Verificar que la carpeta local `data/` y sus comprobantes no contengan datos reales antes de cualquier captura o entrega; `.gitignore` excluye `data/*.txt` y `data/radicados/` del control de versiones.
4. Registrar las horas reales por integrante si la guía las exige; no inventar cifras.
5. Realizar un ensayo de sustentación en el que todos los integrantes puedan explicar el flujo y los módulos.
6. Consultar al profesor si el criterio de prefijo exige una clase `c_main` en `main.py` y qué espera exactamente con “múltiples adjetivos” en los comentarios del código.
7. Si el equipo aprueba la entrega, crear la etiqueta formal de versión; no declarar publicada `v1.0.0` antes de esa aprobación.

**Conclusión:** el proyecto cuenta con estructura documental y funcional principal, 26 pruebas automatizadas aprobadas en la copia de trabajo local, corrección del estado inicial integrada en `main` con GitHub Actions exitoso y pruebas manuales de registro/comprobante para los cuatro tipos. No es correcto afirmar todavía que todos los criterios están cerrados: faltan validaciones manuales de límites, una nueva ejecución local documentada sobre la versión integrada y la preparación de la sustentación.
