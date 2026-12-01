# Pruebas de aceptación — Gestión y Huellitas UdeA

## 1. Alcance

Esta versión utiliza funciones sencillas, archivos de texto separados por el carácter `|` y estadísticas numéricas. No se usan clases, objetos ni gráficas, por indicación del docente.

## 2. Ejecutar las pruebas

Desde la carpeta principal del repositorio:

```bash
python -m unittest discover -s tests -v
```

Las pruebas revisan:

- Validación de nombre, documento, teléfono, correo y fecha.
- Registro y consulta de una PQRS.
- Consecutivos independientes por tipo.
- Cambio de estado permitido.
- Cálculo de estadísticas.
- Registro desde las preguntas del programa y creación del comprobante.
- Comprobante con líneas de exactamente 120 caracteres (también con textos largos), teléfono con su tipo y N/A en la dirección.
- Varias PQRS activas con la misma fecha más antigua.
- Exportación de las estadísticas a un archivo de texto.

## 3. Verificación manual pendiente

- [ ] Ejecutar el menú y seleccionar las cinco opciones.
- [ ] Registrar una solicitud de cada tipo.
- [ ] Confirmar que los cuatro archivos se creen en data/.
- [ ] Consultar una solicitud y ver su radicado en pantalla.
- [ ] Verificar que cada línea del comprobante tenga 120 caracteres.
- [ ] Cambiar el estado siguiendo Registrada → En proceso → Solucionada.
- [ ] Revisar las seis estadísticas y el archivo `data/estadisticas.txt`.
- [ ] Confirmar que los archivos de prueba no contienen datos personales reales.

## 4. Estado de las pruebas

La suite actual tiene 10 pruebas y todas pasan en ejecución local. Este resultado corresponde a la ejecución local de la copia reconstruida a partir de los archivos recibidos. Registra aquí el resultado de GitHub Actions cuando esté disponible.

## 5. Protección de datos

Utilizar datos ficticios para pruebas y capturas. No publicar archivos de datos ni comprobantes con nombres, documentos, teléfonos, correos u otra información personal.