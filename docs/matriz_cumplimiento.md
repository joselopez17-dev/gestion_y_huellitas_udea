# Matriz de cumplimiento de la rúbrica

Esta matriz distingue los entregables del proyecto de las características de la versión simplificada del programa. No se presentan como comprobadas pruebas que todavía no se han ejecutado sobre esta versión.

## 1. Entregables documentales

| Criterio | Evidencia | Estado |
|---|---|---|
| Integrantes y roles | README y acta pública | Presente |
| Nombre, descripción e imagen | README e imágenes del proyecto | Presente |
| Licencia | Archivo LICENSE | Presente |
| Reporte de visión | docs/reporte_vision.md | Presente |
| Requisitos | docs/especificacion_requisitos.md | Actualizado |
| Plan de proyecto y presupuesto | docs/plan_proyecto.md | Presente; revisar horas reales si la guía las solicita |
| Plan de versionado | docs/plan_versionado.md | Presente |
| Código fuente | Carpeta src/ | Simplificado |
| Manual de usuario | docs/manual_de_usuario.md | Actualizado |
| Algoritmo | docs/algoritmo.md | Actualizado |
| Pruebas de aceptación | docs/pruebas_aceptacion.md | Actualizar con los resultados de la nueva versión |

## 2. Funciones de la versión simplificada

| Criterio funcional | Implementación |
|---|---|
| Menú de cinco opciones | src/sistema.py |
| Registro de datos | src/sistema.py |
| Validaciones básicas | src/validaciones.py |
| Cuatro archivos de texto | src/archivos.py |
| Consecutivo independiente por tipo | src/archivos.py |
| Fecha máxima de respuesta de 30 días | src/archivos.py |
| Consulta por tipo y consulta general | src/sistema.py y src/archivos.py |
| Cambio de estado | src/archivos.py |
| Comprobante TXT | src/archivos.py |
| Seis estadísticas numéricas | src/reportes.py |

## 3. Criterios de programación

| Criterio | Estado en esta versión |
|---|---|
| Funciones y modularización | Implementado |
| Variables y estructuras condicionales | Implementado |
| Ciclos | Implementado |
| Listas y diccionarios | Implementado |
| Lectura y escritura de archivos de texto | Implementado |
| Clases y objetos | Retirados para simplificar; si la guía los exige, este criterio no se cumple en esta versión |
| Comprensión de listas | Retirada; si la guía la exige, este criterio no se cumple en esta versión |
| Gráficas | Retiradas para simplificar; si la guía las exige, este criterio no se cumple en esta versión |

## 4. Pruebas

Se actualizaron las pruebas automatizadas para utilizar las funciones nuevas. La suite debe ejecutarse en la rama desarrollo con:

```bash
python -m unittest discover -s tests -v
```

El flujo de GitHub Actions se ejecuta automáticamente al subir cambios a desarrollo y prueba en Ubuntu y Windows con Python 3.12. El resultado de esa ejecución debe revisarse antes de declarar la versión lista.

## 5. Advertencia académica

La versión se simplificó para que el código pueda explicarse con funciones, condicionales, ciclos, listas, diccionarios y archivos de texto. Sin embargo, la documentación anterior de la rúbrica indicaba clases, objetos, comprensión de listas y gráficas. Si esos elementos siguen siendo obligatorios, esta simplificación puede afectar la calificación. La decisión de mantener esta versión debe contrastarse con la indicación más reciente del docente.
