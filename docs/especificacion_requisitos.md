# Especificación de requisitos — Gestión y Huellitas UdeA

## 1. Requisitos funcionales

| ID | Requisito |
|---|---|
| RF-01 | Mostrar un menú con cinco opciones: registrar, consultar, cambiar estado, estadísticas y salir. |
| RF-02 | Repetir el menú hasta que el usuario seleccione salir. |
| RF-03 | Solicitar los datos de la persona, la solicitud, la mascota y el campus. |
| RF-04 | Validar los datos principales antes de guardarlos. |
| RF-05 | Guardar cada tipo de PQRS en un archivo de texto independiente. |
| RF-06 | Asignar un consecutivo independiente para cada tipo de solicitud. |
| RF-07 | Calcular una fecha máxima de respuesta 30 días después de la radicación. |
| RF-08 | Iniciar cada solicitud con estado Registrada. |
| RF-09 | Permitir consultar solicitudes por tipo y consultar el listado general. |
| RF-10 | Permitir los cambios Registrada → En proceso → Solucionada. |
| RF-11 | Guardar la fecha de respuesta cuando la solicitud pase a Solucionada. |
| RF-12 | Generar un comprobante TXT con los datos principales de la solicitud, sin incluir la descripción. |
| RF-13 | Mostrar seis estadísticas: promedio de respuesta, cantidad por tipo, cantidad por mascota, cantidad por estado, solicitud activa más antigua y solicitudes vencidas o próximas a vencer. |

## 2. Datos solicitados

- Nombre completo.
- Tipo y número de documento.
- Tipo y número de teléfono.
- Correo electrónico y dirección opcional.
- Tipo de solicitud y fecha de radicación.
- Canal de recepción.
- Asunto y descripción.
- Tipo de mascota y campus relacionado.

## 3. Archivos

El programa utiliza cuatro archivos de texto dentro de `data/`:

- `Peticion.txt`
- `Queja.txt`
- `Reclamo.txt`
- `Sugerencia.txt`

Cada línea contiene los datos de una solicitud separados por el carácter `|`. Los consecutivos son independientes por archivo. El carácter separador se reemplaza si aparece dentro de un dato ingresado.

Los comprobantes se guardan en `data/radicados/`.

## 4. Organización del programa

- `src/main.py`: inicia el programa.
- `src/sistema.py`: interacción con el usuario.
- `src/validaciones.py`: funciones de validación.
- `src/archivos.py`: lectura y escritura de archivos.
- `src/reportes.py`: cálculos estadísticos.

La implementación se organiza mediante funciones y utiliza variables, condicionales, ciclos, listas, diccionarios y archivos de texto.

## 5. Alcance de la versión simplificada

Para reducir la complejidad del código se retiraron las clases, los objetos, el almacenamiento JSON y la generación de gráficas. Por esa razón, los criterios de la rúbrica que exijan expresamente clases, objetos o gráficas deben revisarse con el docente antes de entregar esta versión.
