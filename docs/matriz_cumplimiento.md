# Matriz de cumplimiento de la rúbrica

Esta matriz contrasta los criterios de la guía del proyecto con los archivos y el funcionamiento documentado del repositorio. La revisión se actualizó después de integrar el proyecto en `main` y verificar la ejecución de GitHub Actions.

**Estados:** Cumple = evidencia verificable en el repositorio o en la ejecución automatizada; Parcial = existe evidencia, pero falta un elemento solicitado o una validación; Pendiente = requiere una acción o evidencia que todavía no está registrada.

## 1. Entregables documentales

| N.º | Criterio de la guía | Evidencia | Estado |
|---:|---|---|---|
| 1 | Integrantes del equipo | Cinco integrantes, programa académico y roles en `README.md` | Cumple |
| 2 | Programa académico, habilidades y fortalezas | Se incluyen los programas y roles. Las fortalezas individuales no se publican por decisión del equipo; la guía las solicita expresamente. | Parcial |
| 3 | Nombre, descripción e imagen representativa | Nombre, descripción, logo e imagen del proyecto en `README.md` y `images/` | Cumple |
| 4 | Licencia | Archivo `LICENSE` con licencia MIT | Cumple |
| 5 | Reporte de visión | `docs/reporte_vision.md` | Cumple como entregable presente; revisar con el equipo antes de sustentar |
| 6 | Requisitos funcionales y no funcionales | `docs/especificacion_requisitos.md` | Cumple como entregable presente |
| 7 | Plan de proyecto, cronograma/Gantt y presupuesto | `docs/plan_proyecto.md`; estimación de 50 horas, presupuesto y cronograma | Parcial: faltan horas reales por integrante y confirmar el inicio real del proyecto |
| 8 | Plan de versionado y avance en días | `docs/plan_versionado.md`; convención, hitos y días estimados | Parcial: el día 0 (15/10/2026) sigue siendo provisional; no hay etiqueta formal v1.0.0 |
| 9 | Código fuente dentro de `src/` | `main.py`, `sistema.py`, `validaciones.py`, `archivos.py`, `reportes.py` | Cumple |
| 10 | Manual de usuario dentro de `docs/` | `docs/manual_de_usuario.md` y checklist `docs/pruebas_aceptacion.md` | Parcial: manual presente; falta completar y registrar la aceptación manual |
| 11 | Repositorio con carpetas requeridas | `src/`, `docs/`, `images/`, `data/`; además `tests/` | Cumple |
| 12 | Sustentación: programa ejecutable y dominio del código | Código integrado y pruebas automatizadas aprobadas; la preparación oral corresponde al equipo | Parcial: falta registrar el ensayo y la aceptación manual del equipo |
| 13 | Fechas y entregas de la guía | Documentos de proyecto y versionado presentes; cronograma histórico conservado | Parcial: el equipo debe confirmar fechas reales y conservar evidencia de entregas |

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

| Criterio | Evidencia en el código | Estado |
|---|---|---|
| Menú de cinco opciones | `src/sistema.py` y prueba automatizada del menú | Cumple en pruebas automatizadas |
| Registro y validación de datos | `src/sistema.py`, `src/validaciones.py` | Cumple en pruebas automatizadas |
| Cuatro archivos planos independientes | `src/archivos.py`; Peticion.txt, Queja.txt, Reclamo.txt y Sugerencia.txt | Cumple en pruebas automatizadas |
| Consecutivo independiente por tipo | Cálculo del siguiente ID dentro del archivo de cada tipo | Cumple en pruebas automatizadas |
| Fecha máxima de respuesta de 30 días calendario | Cálculo a partir de la fecha de radicación | Cumple en pruebas automatizadas |
| Estado inicial y transiciones | Registrada → En proceso → Solucionada | Cumple en pruebas automatizadas |
| Consulta por tipo y consecutivo | Consulta individual y resumen general | Cumple en pruebas automatizadas |
| Radicado TXT de 120 caracteres | Generación de comprobante; exclusión de descripción y dirección N/A | Cumple en pruebas automatizadas |
| Estadística obligatoria y cinco adicionales | Seis indicadores en `src/reportes.py` | Cumple en pruebas automatizadas |

## 4. Criterios de programación

| Criterio | Evidencia | Estado |
|---|---|---|
| Clases y objetos | `c_sistema`, `c_validaciones`, `c_archivos`, `c_reportes` | Cumple |
| Comprensión de listas | Usada en almacenamiento y reportes | Cumple |
| Modularización | Módulos separados para interacción, validación, persistencia y reportes | Cumple |
| Prefijo `c_` para clases con nombre asociado al archivo | Las clases de los módulos principales usan el prefijo. `src/main.py` es el punto de entrada y define la función `main()`, no una clase `c_main`. | Parcial / confirmar interpretación con el profesor |
| Comentarios del código con múltiples adjetivos para cada elemento | Los módulos tienen comentarios identificadores, pero no hay comentarios descriptivos extensos para cada elemento. La redacción de este criterio en la guía es ambigua y debe confirmarse con el profesor. | Parcial |
| Pruebas automatizadas | `tests/test_core.py`, `tests/test_aceptacion.py` y GitHub Actions | Cumple: 24/24 en Ubuntu y Windows, Python 3.12 |
| Protección de datos generados | `.gitignore` excluye datos y radicados locales | Cumple |

## 5. Evidencia de integración continua

La integración de `desarrollo` en `main` se realizó mediante el pull request [#1](https://github.com/joselopez17-dev/gestion_y_huellitas_udea/pull/1), con commit integrado `661178d0d8a7a0c1529ff4223c2328fe3838f621`.

La ejecución de GitHub Actions asociada a `main` terminó correctamente el 28 de noviembre de 2026 (hora de Colombia). Los dos trabajos finalizaron con éxito:

- Ubuntu: aprobado.
- Windows: aprobado.
- Python: 3.12.
- Resultado documentado por el proyecto: 24 pruebas aprobadas (16 generales y 8 de aceptación).

[Consultar ejecución de GitHub Actions](https://github.com/joselopez17-dev/gestion_y_huellitas_udea/actions/runs/46224267761).

La aprobación de pruebas automatizadas no sustituye la ejecución manual del programa por parte del equipo.

## 6. Pendientes para cerrar la evaluación

1. Completar el apartado de habilidades y fortalezas solo con información aprobada por cada integrante. No se inventan perfiles.
2. Registrar las horas reales de trabajo y confirmar la fecha de inicio usada para el conteo de días.
3. Ejecutar y completar el checklist manual en `docs/pruebas_aceptacion.md`, con datos ficticios.
4. Realizar un ensayo de sustentación en el que todos los integrantes puedan explicar el flujo y los módulos.
5. Consultar al profesor si el criterio de prefijo exige una clase `c_main` en `main.py` y qué espera exactamente con “múltiples adjetivos” en los comentarios del código.
6. Si el equipo aprueba la entrega, crear la etiqueta formal de versión; no se declara publicada `v1.0.0` mientras siga pendiente esa aprobación.

**Conclusión:** el repositorio contiene la estructura documental y funcional principal, y la integración continua está aprobada en ambas plataformas. Todavía no es correcto afirmar que cumple absolutamente todos los criterios: permanecen parciales los puntos de fortalezas individuales, registro de horas/fechas, aceptación manual, preparación de sustentación y dos instrucciones ambiguas de programación.
