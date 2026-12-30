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
