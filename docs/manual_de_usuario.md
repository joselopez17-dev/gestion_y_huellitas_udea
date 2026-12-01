# Manual de usuario — Gestión y Huellitas UdeA

![Logo de Gestión y Huellitas UdeA](../images/logo_huellitas.svg)

## 1. Propósito

El programa permite registrar, consultar y hacer seguimiento a Peticiones, Quejas, Reclamos y Sugerencias (PQRS).

## 2. Requisitos y ejecución

Se necesita Python 3. No se requieren librerías externas.

Desde la carpeta principal del proyecto, ejecute:

```bash
python -m src.main
```

Para ejecutar las pruebas:

```bash
python -m unittest discover -s tests -v
```

## 3. Menú principal

1. Registrar PQRS.
2. Consultar PQRS.
3. Registrar Cambio en PQRS.
4. Ver estadísticas.
5. Salir.

Escriba el número de la opción y presione Enter.

## 4. Registrar una PQRS

El programa solicita nombre, documento, teléfono, correo, dirección, tipo de solicitud, fecha, canal, asunto, descripción, tipo de mascota y campus.

Si un dato no cumple una regla básica, el programa vuelve a solicitarlo.

Al guardar, el programa asigna un consecutivo, establece el estado como Registrada, calcula la fecha máxima de respuesta sumando 30 días a la fecha de radicación y muestra en pantalla el comprobante (radicado), que también se guarda en un archivo.

## 5. Consultar PQRS

Seleccione la opción 2. Puede consultar un tipo de solicitud o elegir Todas para ver el listado general. Para ver un radicado, escriba el consecutivo (si eligió Todas, primero el tipo): el programa lo muestra en pantalla con el estado actual y lo guarda en un archivo.

## 6. Cambiar el estado

Seleccione la opción 3. Indique el tipo y el consecutivo. El orden permitido es:

**Registrada → En proceso → Solucionada**

Al marcar una solicitud como Solucionada, se guarda la fecha de respuesta.

## 7. Ver estadísticas

Seleccione la opción 4. El programa muestra:

1. Promedio de días de respuesta.
2. Cantidad por tipo de solicitud.
3. Cantidad por tipo de mascota.
4. Cantidad por estado.
5. PQRS activa más antigua.
6. PQRS vencidas o próximas a vencer en cinco días o menos.

Si todavía no hay solicitudes solucionadas, el promedio aparece como Sin datos. Si varias PQRS activas comparten la fecha más antigua, se muestran todas.

Además de mostrarlas en pantalla, el programa guarda las estadísticas en `data/estadisticas.txt`.

## 8. Archivos de texto y comprobantes

Los registros se guardan en cuatro archivos dentro de `data/`: Peticion.txt, Queja.txt, Reclamo.txt y Sugerencia.txt.

Los comprobantes se guardan en `data/radicados/`. Cada línea del comprobante tiene 120 caracteres, está dentro de un marco con secciones (radicado, solicitante, clasificación y resumen), muestra el teléfono con su tipo, escribe N/A si no hay dirección y no incluye la descripción detallada.

El archivo utiliza el símbolo `|` para separar los datos. Si el usuario escribe ese símbolo, el programa lo reemplaza por una barra diagonal para no dañar el registro.

## 9. Privacidad

No publique datos personales reales en el repositorio. Utilice datos ficticios para las pruebas y capturas.

## 10. Cerrar el programa

Seleccione la opción 5.