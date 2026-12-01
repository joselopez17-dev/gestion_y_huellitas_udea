# Algoritmo del sistema — Gestión y Huellitas UdeA

## 1. Inicio

1. Iniciar el programa.
2. Preparar la carpeta y los archivos de datos.
3. Mostrar el menú principal.

## 2. Menú principal

El usuario selecciona una opción:

1. Registrar PQRS.
2. Consultar PQRS.
3. Registrar cambio en PQRS.
4. Ver estadísticas.
5. Salir.

Si selecciona una opción incorrecta, el programa muestra un mensaje y vuelve al menú.

## 3. Registro

1. Pedir los datos al usuario.
2. Validar cada dato.
3. Si un dato no es válido, volver a solicitarlo.
4. Leer el archivo del tipo de solicitud.
5. Asignar el siguiente consecutivo.
6. Calcular la fecha máxima de respuesta.
7. Guardar los datos en el archivo.
8. Generar el comprobante (radicado) de 120 caracteres.
9. Mostrar el radicado en pantalla y guardarlo en un archivo.

## 4. Consulta

1. Preguntar qué tipo de PQRS desea consultar.
2. Leer el archivo correspondiente o los cuatro archivos.
3. Mostrar los registros encontrados.
4. Solicitar el tipo y el consecutivo para abrir un radicado.
5. Mostrar el radicado en pantalla y guardarlo en un archivo.

## 5. Cambio de estado

1. Solicitar tipo y consecutivo.
2. Buscar la solicitud.
3. Mostrar el estado actual.
4. Solicitar el nuevo estado.
5. Permitir únicamente Registrada → En proceso o En proceso → Solucionada.
6. Guardar el cambio.

## 6. Estadísticas

1. Leer los registros de los cuatro archivos.
2. Contar solicitudes por tipo, mascota y estado.
3. Calcular el promedio de días de respuesta.
4. Identificar la fecha más antigua entre las solicitudes activas y listar todas las que la comparten.
5. Identificar las solicitudes vencidas o próximas a vencer.
6. Mostrar los resultados en pantalla y guardarlos en `data/estadisticas.txt`.

## 7. Fin

Cuando el usuario selecciona la opción 5, el programa termina.