# Registro de uso de IA

## Actividad 2

Herramienta: Gemini y ChatGPT. Solicitud real: ayuda en la relaizacion de diagramas con PLANTUML y el proyecto de asistencia.

Diseño: se definieron cinco clases, dos políticas intercambiables y un repositorio en memoria. Se redactaron los archivos PlantUML antes de las versiones de código.

Revisión asistida: la primera versión contenía números mágicos, atributos expuestos, un nombre ambiguo y un error sin contexto. La versión final parametriza umbrales, usa atributos de uso interno, nombra registro y emite ValueError con mensaje. Se actualizó la descripción del diseño para reflejar los atributos internos y parámetros de políticas. Las pruebas comprueban reglas y entradas inválidas.

Pendiente de revisión personal: revisar UML frente a código, exportar imágenes desde PlantUML, ejecutar pruebas, verificar videos, registrar los commits y abrir el pull request. Añadir aquí qué cambios realizó realmente el estudiante después de revisar la propuesta. No afirmar revisiones o acciones no realizadas.

## Actividad 3

| Herramienta utilizada | Tarea solicitada                                      | Resumen de la instrucción                                                        | Verificación realizada                                                                                                                                                                        | Decisión adoptada                                                      |
| --------------------- | ----------------------------------------------------- | -------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| Claude                | Probar y reforzar las validaciones de `componente.py` | Instrucción 1: pruebas de registro y políticas, sin cambiar la arquitectura      | **Claude:** antes de corregir, 7 FAIL y 7 ERROR en subcasos; después, 7 pruebas OK. **Ejecutado por mí:** 7 pruebas OK (dentro de una ejecución de 9) y 9 comprobaciones anteriores correctas | Aceptado con cambios: la condición de conteos pasó a `validar_conteos` |
| Claude                | Crear e integrar `validar_conteos`                    | Instrucción 2: validar conteos, con ejemplos, restricciones y archivo de destino | **Ejecutado por mí:** 2 pruebas de la función OK (9 pruebas en total) y 9 comprobaciones anteriores correctas                                                                                 | Aceptado e incorporado en un commit                                    |
| Claude                | Preparar documentación                                | Registro, verificación, política de IA y README                                  | Borradores generados; mi revisión está pendiente de registrar                                                                                                                                 | Pendiente                                                              |
| Claude                | Revisar el rechazo de booleanos                       | Rechazar `True`, `False`, decimales, texto y nulos                               | La función ya usaba `type(valor) is not int`. Las pruebas propuestas en esa respuesta no se ejecutaron por separado                                                                           | Sin cambios propuestos en la función; decisión pendiente               |
| Claude                | Crear `src/pruebas_actividad3.py`                     | Casos normales, límite e inválidos, sin modificar la función                     | **Claude:** 8 pruebas OK. **Ejecutado por mí:** pendiente                                                                                                                                     | Pendiente                                                              |
| Claude                | Documentar el uso de IA                               | Tabla que distingue propuestas y resultados ejecutados                           | Pendiente de revisión                                                                                                                                                                         | Pendiente                                                              |

### Instrucción 1

Propuesta por Claude y aceptada por mí.

```text
CONTEXTO: Proyecto en Python 3 de alerta temprana de baja asistencia.
src/componente.py usa los patrones Strategy y Repository.
TAREA: Genera pruebas para RegistroAsistencia y las dos políticas, y
corrige las validaciones que fallen.
EJEMPLOS: (15 de 20) -> REGULAR con mínimo 75; (12 de 20) -> ALERTA;
(21 de 20) -> ValueError; (12.5 de 20) -> ValueError.
RESTRICCIONES: Solo librería estándar (unittest). No cambiar clases,
métodos ni arquitectura. Usar datos ficticios. Los umbrales 75 % y
5 faltas son valores de ejemplo.
FORMATO: src/test_componente.py, los cambios mínimos en componente.py
y una tabla de casos normales, límite e inválidos.
```

### Instrucción 2 (ajustada)

Se precisaron el nombre de la función, el archivo de destino y los ejemplos.

```text
Contexto: Mi proyecto académico en Python permite identificar estudiantes
con baja asistencia. Existe una clase RegistroAsistencia que recibe la
cantidad de asistencias y el total de clases.
Tarea: Genera una función llamada validar_conteos(asistencias,
total_clases) para verificar la validez de estos datos antes de calcular
el porcentaje de asistencia.
Ejemplos:
* 12 asistencias de 20 clases: válido.
* 0 asistencias de 20 clases: válido.
* 20 asistencias de 20 clases: válido.
* 21 asistencias de 20 clases: inválido.
* Total de clases igual a cero: inválido.
* Asistencias negativas: inválido.
* Valores decimales o cadenas de texto: inválidos.
Restricciones: Utilizar Python 3, sin dependencias externas, respetar los
principios de diseño orientado a objetos, no utilizar datos personales y
no modificar las funcionalidades existentes.
Formato: Proporcionar el código para el archivo
src/validacion_asistencia.py, explicar su funcionamiento e indicar cómo
integrarlo dentro del proyecto existente.
```

### No implementado

- Evitar que `guardar` sobrescriba un código repetido: cambia el comportamiento actual.
- Hacer que `main.py` use `componente.py`: queda fuera del alcance.
