# Registro del uso de inteligencia artificial

## 1. Introducción

Durante el desarrollo del proyecto conductor alerta-asistencia,
utilicé herramientas de inteligencia artificial como apoyo para
el análisis, diseño, programación, documentación y verificación
del componente de asistencia académica.

Las herramientas utilizadas fueron ChatGPT y Claude.
Su participación fue complementaria y la responsabilidad
sobre el producto final corresponde al desarrollador.

## 2. Registro de interacciones con IA

| Herramienta | Tarea                       | Instrucción proporcionada                                                                    | Verificación realizada                                                          | Decisión                                                              |
| ----------- | --------------------------- | -------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| ChatGPT     | Formulación del proyecto    | Orientar la definición del problema, alcance y criterios de éxito del sistema de asistencia. | Revisé la correspondencia con el problema académico.                            | Adaptar la propuesta al proyecto conductor.                           |
| ChatGPT     | Diseño orientado a objetos  | Proponer clases, responsabilidades y patrones de diseño para el componente.                  | Comparar las clases y métodos con la implementación en Python.                  | Utilizar Strategy y Repository según las necesidades del proyecto.    |
| Claude      | Asistencia en el desarrollo | Revisar y proponer mejoras al componente de asistencia.                                      | Contrastar las propuestas con el código y las pruebas de la Actividad 3.        | Incorporar únicamente las propuestas verificadas.                     |
| ChatGPT     | Validación de datos         | Proponer una función que rechace conteos inválidos de asistencia.                            | Revisé los tipos de datos y las restricciones de los conteos.                   | Conservar la validación de entradas.                                  |
| ChatGPT     | Desarrollo con TDD          | Orientar la implementación de una política combinada mediante pruebas automatizadas.         | Ejecuté los ciclos de prueba, implementación y refactorización.                 | Aceptar la implementación después de obtener cinco pruebas aprobadas. |
| ChatGPT     | Pruebas de regresión        | Proponer casos normales, límite e inválidos utilizando pytest.                               | Revisar los resultados obtenidos mediante la ejecución local de pytest.         | Incorporar los casos que correspondan al comportamiento esperado.     |
| ChatGPT     | Documentación técnica       | Organizar el README, los diagramas UML y las decisiones arquitectónicas.                     | Contrastar la documentación con los archivos y funcionalidades del repositorio. | Adaptar la documentación al alcance real del proyecto.                |
| ChatGPT     | Calidad del software        | Proponer indicadores de calidad basados en ISO/IEC 25010:2023.                               | Revisar la pertinencia y posibilidad de medir los indicadores.                  | Seleccionar cuatro características relevantes para el prototipo.      |

## 3. Riesgos identificados

Durante el uso de herramientas de IA consideré los siguientes riesgos:

- Generación de código incorrecto.
- Propuestas incompatibles con la estructura del proyecto.
- Referencias a funciones o dependencias inexistentes.
- Complejidad innecesaria en el diseño.
- Exposición de información sensible.
- Aceptación de resultados sin verificación.

## 4. Verificación de los resultados

La verificación de las propuestas se realiza mediante:

- Lectura y revisión del código generado.
- Ejecución de pruebas unitarias.
- Pruebas con entradas normales, límite e inválidas.
- Aplicación del ciclo TDD.
- Revisión de los cambios mediante Git.
- Comparación de la documentación con el código implementado.

## 5. Incidencia durante el desarrollo

Durante la implementación de las pruebas automatizadas se
presentaron errores de importación relacionados con los archivos
componente.py y validacion_asistencia.py.

Fue necesario revisar la estructura del repositorio, recuperar
los componentes correspondientes y repetir la ejecución de las
pruebas.

Esta experiencia me permitió comprender que una propuesta de IA
no debe aceptarse automáticamente, incluso cuando parece correcta.

## 6. Reflexión personal

Considero que la inteligencia artificial es una herramienta
valiosa para agilizar el desarrollo de software y facilitar
el aprendizaje de nuevos conceptos. Sin embargo, no sustituye
el conocimiento, el criterio técnico ni la responsabilidad
del ingeniero de software.

En mi proyecto, la IA cumple una función de apoyo, mientras que
la aceptación de las propuestas depende de su revisión y
verificación mediante evidencias concretas.

## 7. Declaración de responsabilidad

Declaro el uso de ChatGPT y Claude como herramientas de apoyo
durante el desarrollo del proyecto conductor.

Asumo la responsabilidad sobre el código, las decisiones de
diseño, las pruebas, la documentación y los resultados finales.

Autor: Benjamin Cadillo.
Maestría en Ingeniería de Software con Inteligencia Artificial.
Posgrado UPEA - Gestión 2026.


## Documentacion de las actividades anteriores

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
