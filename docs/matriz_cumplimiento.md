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
| Pruebas de aceptación | docs/pruebas_aceptacion.md | Actualizado; aceptación manual pendiente |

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
| Comprobante TXT de 120 caracteres, mostrado en pantalla al registrar y consultar | src/archivos.py y src/sistema.py |
| Seis estadísticas numéricas, mostradas y exportadas a `data/estadisticas.txt` | src/reportes.py y src/archivos.py |

## 3. Criterios de programación

| Criterio | Estado en esta versión |
|---|---|
| Funciones y modularización | Implementado |
| Variables y estructuras condicionales | Implementado |
| Ciclos | Implementado |
| Listas y diccionarios | Implementado |
| Lectura y escritura de archivos de texto | Implementado |
| Clases y objetos | No se usan, por indicación del docente de limitarse a lo visto en clase |
| Comprensión de listas | No se usa, por la misma indicación del docente |
| Gráficas | No se usan; el programa trabaja solo en consola |

## 4. Pruebas

La suite automatizada contiene 10 pruebas. En la ejecución local de la copia reconstruida desde los archivos recibidos, las 10 pruebas pasaron. Para repetir la ejecución:

```bash
python -m unittest discover -s tests -v
```

El flujo de GitHub Actions está configurado para ejecutar las pruebas en Ubuntu y Windows con Python 3.12. El resultado de la ejecución correspondiente a esta actualización debe revisarse antes de declarar la versión lista.

## 5. Nota académica

El docente indicó que el programa debe ser sencillo, usar solo los temas vistos en clase y ejecutarse desde la consola. Por eso el código se explica con funciones, condicionales, ciclos, listas, diccionarios y archivos de texto. Cualquier integrante debe poder explicar cualquier parte del código en la sustentación.