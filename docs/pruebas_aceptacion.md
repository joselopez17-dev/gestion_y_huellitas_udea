# Pruebas de aceptación — Gestión y Huellitas UdeA

## 1. Alcance

Esta versión utiliza funciones sencillas, archivos de texto separados por el carácter `|` y estadísticas numéricas. Se retiraron las clases, los objetos y las gráficas.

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

## 3. Verificación manual pendiente

- [ ] Ejecutar el menú y seleccionar las cinco opciones.
- [ ] Registrar una solicitud de cada tipo.
- [ ] Confirmar que los cuatro archivos se creen en data/.
- [ ] Consultar una solicitud y generar su comprobante.
- [ ] Verificar que cada línea del comprobante tenga 120 caracteres.
- [ ] Cambiar el estado siguiendo Registrada → En proceso → Solucionada.
- [ ] Revisar las seis estadísticas.
- [ ] Confirmar que los archivos de prueba no contienen datos personales reales.

## 4. Estado de las pruebas

Las pruebas anteriores correspondían a la implementación basada en clases y objetos y no deben utilizarse como evidencia de que esta versión simplificada funciona. La suite fue reescrita; registra aquí el resultado de la nueva ejecución local y de GitHub Actions cuando esté disponible.

## 5. Protección de datos

Utilizar datos ficticios para pruebas y capturas. No publicar archivos de datos ni comprobantes con nombres, documentos, teléfonos, correos u otra información personal.
