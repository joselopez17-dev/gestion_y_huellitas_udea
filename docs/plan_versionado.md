# Plan de versionado — Gestión y Huellitas UdeA

## 1. Convención

Se utiliza versionado semántico MAYOR.MENOR.PARCHE:

- **MAYOR:** versión estable de entrega final.
- **MENOR:** incorporación de una funcionalidad o módulo completo.
- **PARCHE:** corrección puntual sin ampliar el alcance.

Los nombres de versión de esta tabla identifican hitos de trabajo. La etiqueta formal de Git (tag) se creará cuando el equipo apruebe cada versión estable.

## 2. Base para contar los días

El acta del equipo registra una reunión inicial el **22 de agosto de 2026**. Esta es una fecha comprobable de trabajo organizativo, pero no necesariamente coincide con el inicio del desarrollo del software. Para el conteo provisional de las versiones se conserva el **15 de octubre de 2026** como día 0, fecha consignada en la versión anterior del plan y que debe ser confirmada por el equipo. El historial de GitHub muestra actividad del repositorio desde el **20 de octubre de 2026**, lo cual tampoco demuestra por sí solo el inicio real del proyecto.

Tomando provisionalmente el 15 de octubre como día 0, el 7 de noviembre corresponde al día 23. La fecha de inicio continúa siendo provisional y debe confirmarse con el equipo; no se modifica aquí el cronograma histórico.

## 3. Hitos y avances comprobables

| Versión propuesta | Fecha | Día estimado | Procedimiento o avance verificable | Estado |
|---|---|---:|---|---|
| v0.0.1 | 20 oct 2026 | 5 | Primeros ajustes registrados en GitHub sobre el README del proyecto | Evidencia en historial |
| v0.1.0 | 7 nov 2026 | 23 | Organización documental, matriz de rúbrica, acta combinada pública y estructura de carpetas | Incorporado en `main` |
| v0.2.0 | 7 nov 2026 | 23 | Implementación de validaciones.py, archivos.py, reportes.py y menú principal | Incorporado en `main` |
| v0.2.1 | 7 nov 2026 | 23 | Pruebas de validaciones, almacenamiento, consulta, cambio de estado, estadísticas y radicado | 13 pruebas aprobadas antes de los últimos ajustes |
| v0.2.2 | 7 nov 2026 | 23 | Corrección de registro y cambio de estado cuando falla la generación del radicado; promedio muestra “Sin datos” cuando corresponde | 16 pruebas aprobadas en Ubuntu y Windows con Python 3.12 |
| v0.2.3 | 7 nov 2026 | 23 | Se agregan pruebas automatizadas con datos ficticios | Versión previa a la simplificación del código |
| v0.3.0 | 1 dic 2026 | 47 | Radicado con tipo de teléfono y secciones, radicado en pantalla al registrar y consultar, estadísticas exportadas a archivo, empates en la PQRS más antigua y 10 pruebas | 10 pruebas aprobadas en ejecución local |
| v1.0.0 | Por definir | — | Versión de entrega después de revisión completa, pruebas en el equipo y aprobación grupal | Pendiente |

No se asignan porcentajes de avance sin un registro real de horas. Cuando el equipo lleve el control de tiempo, el avance porcentual podrá calcularse respecto de las 50 horas estimadas en el plan de proyecto.

## 4. Ramas de trabajo

- `main`: rama principal de entrega. Contiene la versión integrada del proyecto.
- `desarrollo`: rama de trabajo conservada para correcciones y mejoras posteriores.
- `modulo/nombre`: ramas opcionales para trabajar de forma aislada en módulos específicos, por ejemplo `modulo/validaciones`.

## 5. Procedimiento para publicar una versión

1. Trabajar el módulo o documento en `desarrollo`.
2. Ejecutar las pruebas automatizadas y revisar manualmente los cambios.
3. Corregir los errores encontrados.
4. Actualizar esta tabla con la fecha y el avance real.
5. Cuando el equipo apruebe la versión, integrar los cambios a `main` y crear la etiqueta correspondiente.

## 6. Estado de integración

El 28 de noviembre de 2026 (hora de Colombia), los cambios de `desarrollo` se integraron en `main` mediante el pull request [#1](https://github.com/joselopez17-dev/gestion_y_huellitas_udea/pull/1). El commit integrado es `661178d0d8a7a0c1529ff4223c2328fe3838f621`. La ejecución de GitHub Actions asociada a `main` finalizó correctamente en Ubuntu y Windows: [ver ejecución](https://github.com/joselopez17-dev/gestion_y_huellitas_udea/actions/runs/46224267761).

La etiqueta `v1.0.0` no se declara publicada en este documento: su creación queda sujeta a la aprobación final del equipo y al cierre de la aceptación manual.

## 7. Control de cambios

Los cambios de alcance deben ser acordados por el equipo, registrados en el acta combinada y reflejados en una nueva versión. Ningún avance futuro se marcará como realizado hasta que exista evidencia en el repositorio.