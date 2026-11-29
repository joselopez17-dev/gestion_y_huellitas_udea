# Pruebas de aceptación — Gestión y Huellitas UdeA

## 1. Datos de las sesiones

### Ejecución automatizada local

- **Fecha:** 29 de noviembre de 2026.
- **Sistema operativo:** Windows.
- **Versión de Python:** no registrada en la salida compartida.
- **Rama y commit local:** no registrados en la evidencia compartida.
- **Comando:** `python -m unittest discover -s tests -v`.
- **Resultado:** **26/26 pruebas aprobadas**.

### Sesión de pruebas manuales

- **Fecha:** 29 de noviembre de 2026.
- **Sistema operativo:** Windows.
- **Persona que prueba:** no registrada.
- **Versión de Python:** no registrada.
- **Rama y commit local:** no registrados.
- **Datos utilizados:** registros de prueba. No incluir datos personales reales en capturas, archivos públicos o evidencias del repositorio.

## 2. Evidencia de aceptación automatizada

**Resultado local: aprobada, 26/26.**

La salida compartida muestra 26 pruebas aprobadas, sin fallos ni errores. Incluye:

- 8 pruebas de aceptación en `tests/test_aceptacion.py`.
- 16 pruebas generales en `tests/test_core.py`.
- 2 pruebas de gráficas en `tests/test_graficas.py`.

Entre los comportamientos cubiertos se encuentran persistencia, menú, registro de los cuatro tipos, validaciones, comprobantes de 120 caracteres, transiciones de estado, estadísticas y generación de gráficas.

**Integración continua histórica:** GitHub Actions aprobó 24/24 pruebas (16 generales y 8 de aceptación) en Ubuntu y Windows con Python 3.12, sobre el commit `661178d0d8a7a0c1529ff4223c2328fe3838f621`, el 28 de noviembre de 2026 (hora de Colombia). Esta evidencia corresponde a una ejecución anterior y no sustituye una nueva ejecución de CI después de integrar los últimos cambios.

[Consultar ejecución histórica de GitHub Actions](https://github.com/joselopez17-dev/gestion_y_huellitas_udea/actions/runs/46224267761).

## 3. Preparación

- [x] Abrir una terminal en la carpeta raíz del repositorio.
- [x] Ejecutar `python -m unittest discover -s tests -v`.
- [x] Confirmar que las pruebas automatizadas terminan sin errores (26/26 en la copia de trabajo local).
- [ ] Repetir la ejecución en la rama y commit que se entregarán.
- [ ] Confirmar que la carpeta `data` no contiene datos reales o registros antiguos que alteren una prueba limpia.

## 4. Prueba de registro

En la sesión manual se registraron peticiones de prueba y se comprobó que el sistema asignara consecutivos. También se registró una tercera petición después de la corrección del comprobante.

- [x] El menú presenta las cinco opciones solicitadas.
- [ ] Un nombre con números es rechazado y vuelve a solicitarse (no hay evidencia manual registrada).
- [ ] Un documento con letras o caracteres especiales es rechazado (no hay evidencia manual registrada).
- [ ] Un teléfono que no contiene exactamente 10 dígitos es rechazado (no hay evidencia manual registrada).
- [ ] Un correo sin estructura válida es rechazado (no hay evidencia manual registrada).
- [x] Una fecha futura o con formato incorrecto es rechazada durante las pruebas manuales.
- [x] La dirección se puede dejar vacía y aparece como N/A en el comprobante.
- [ ] Se verificaron manualmente todas las longitudes de asunto y descripción (pendiente).
- [x] Se asignaron consecutivos a las peticiones de prueba (#000001, #000002 y #000003).
- [x] La fecha máxima de respuesta corresponde a 30 días calendario después de la fecha de radicación.
- [x] Una solicitud nueva queda registrada con estado inicial Registrada.
- [ ] Registrar manualmente una solicitud de cada uno de los cuatro tipos (pendiente; la sesión manual documentada incluyó peticiones).

## 5. Prueba de almacenamiento y persistencia

- [x] Se observaron los cuatro archivos `Peticion.txt`, `Queja.txt`, `Reclamo.txt` y `Sugerencia.txt` dentro de `data`.
- [x] El archivo de Peticiones conservó los registros y consecutivos 1 y 2; luego se generó el consecutivo 3.
- [x] Los cuatro archivos se crean; los archivos de tipos sin solicitudes permanecieron vacíos, como corresponde.
- [x] La consulta general permitió revisar los registros almacenados.
- [x] La persistencia y consulta se encuentran cubiertas también por pruebas automatizadas.
- [ ] Completar una verificación manual de consulta por tipo para cada uno de los cuatro tipos (pendiente).

## 6. Prueba de radicado

Se revisaron los comprobantes de las peticiones #000001 y #000002, y se generó un nuevo comprobante #000003 después de la corrección del estado inicial.

- [x] Los comprobantes se guardan dentro de `data/radicados`.
- [x] El generador comprueba mediante una aserción que cada línea tenga exactamente 120 caracteres; además, las pruebas automatizadas de radicado fueron aprobadas.
- [x] El comprobante muestra consecutivo, fechas y datos del solicitante.
- [x] La dirección vacía aparece como N/A.
- [x] La descripción detallada no aparece en el comprobante.
- [x] El nuevo comprobante #000003 mostró `Estado: Registrada`, aunque la petición anterior #000001 ya había sido solucionada.
- [ ] Volver a generar o verificar comprobantes para Queja, Reclamo y Sugerencia cuando existan registros de esos tipos.

**Observación:** el comprobante #000001 generado antes del ajuste mostraba el estado actual `Solucionada`. Se ajustó localmente la generación para conservar y mostrar el estado inicial. El comprobante nuevo #000003 mostró `Registrada`. Los comprobantes antiguos no se actualizan automáticamente.

## 7. Prueba de cambio de estado

- [x] Una solicitud nueva aparece como Registrada.
- [x] Se permitió cambiar de Registrada a En proceso.
- [x] Se permitió cambiar de En proceso a Solucionada.
- [x] Se rechazó pasar directamente de Registrada a Solucionada.
- [ ] La prohibición de retroceder de estado se comprobó manualmente (cubierta por pruebas automatizadas; falta evidencia manual).
- [x] Al quedar Solucionada, se registró la fecha de respuesta.

## 8. Prueba de estadísticas y visualizaciones

- [x] El promedio se calcula con solicitudes solucionadas que tienen fecha de respuesta.
- [x] Cuando no hay solicitudes solucionadas, el sistema muestra que no hay datos suficientes.
- [x] El conteo por tipo de solicitud coincidió con los registros.
- [x] El conteo por tipo de mascota coincidió con los registros.
- [x] La distribución por estado coincidió con los registros.
- [x] Se identificó la PQRS activa más antigua.
- [x] Se identificaron las solicitudes vencidas o próximas a vencer; en la sesión no había ninguna.
- [x] Se generaron las cuatro gráficas: por tipo, estado, mes y campus.

## 9. Resultado y evidencias

| Prueba | Resultado | Observaciones o evidencia |
|---|---|---|
| Pruebas automatizadas locales | Aprobada | 26/26; Windows; salida de terminal compartida el 29/11/2026 |
| Integración continua histórica | Aprobada | 24/24; Ubuntu y Windows; Python 3.12; commit `661178d` |
| Preparación manual | Parcial | Se abrió el programa desde la raíz con `python -m src.main` |
| Registro | Parcial | Tres peticiones registradas; validaciones adicionales cubiertas por pruebas automáticas |
| Almacenamiento y persistencia | Parcial | Cuatro archivos visibles; registros en Peticion.txt; consulta general comprobada |
| Radicado | Parcial | Comprobantes de Petición revisados; nuevo comprobante #000003 mostró estado inicial Registrada |
| Cambio de estado | Aprobada en las transiciones probadas | Se comprobó Registrada → En proceso → Solucionada y el rechazo del salto directo |
| Estadísticas | Aprobada en la sesión | Seis indicadores consultados y contrastados con los registros de prueba |
| Gráficas | Aprobada en la sesión | Se generaron y observaron cuatro archivos PNG |

### Incidentes y correcciones

| N.º | Descripción | Estado |
|---:|---|---|
| 1 | El comprobante generado para una PQRS ya solucionada mostraba el estado actual en vez del estado inicial solicitado por la rúbrica. | Corregido en la copia de trabajo local; el nuevo comprobante #000003 mostró `Registrada`. Pendiente integrar el cambio en el repositorio y repetir CI. |
| 2 | La ejecución directa `python src/main.py` produjo un error de importación relativa. | Se confirmó que el comando correcto desde la raíz es `python -m src.main`. |

### Aprobación del equipo

- **Conclusión:** aceptación manual parcial; no declarar la aceptación final del equipo todavía.
- **Integrantes que participaron:** no registrados en la evidencia.
- **Fecha de sesión:** 29 de noviembre de 2026.
- **Aprobación final:** pendiente de completar las pruebas restantes y realizar la revisión del equipo.

**Protección de datos:** utilizar datos ficticios para pruebas y capturas. No publicar archivos de datos, comprobantes ni registros que contengan nombres, documentos, teléfonos, correos u otra información personal.
