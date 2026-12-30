# Ficha del proyecto conductor

## Problema y contexto
En el seguimiento académico, los conteos y porcentajes de asistencia pueden revisarse de forma tardía o con criterios inconsistentes. El prototipo propone un componente que valide los registros y permita identificar alertas de baja asistencia de manera reproducible.

## Usuarios
Personal académico responsable del seguimiento estudiantil y desarrolladores encargados de mantener el componente.

## Alcance
Incluye registro de conteos, validación, cálculo del porcentaje y faltas, almacenamiento temporal en memoria, evaluación por porcentaje, por inasistencias y combinación de criterios. Excluye interfaz web, persistencia definitiva, integración institucional, datos personales, predicción por IA y sanciones automáticas.

## Criterios de éxito propuestos
- El 100 % de los casos funcionales definidos debe producir el porcentaje, número de faltas y alerta esperados.
- El 100 % de los casos inválidos definidos debe rechazarse sin generar registros inconsistentes.
- El 100 % de las pruebas de regresión debe pasar después de refactorizar.
- Una evaluación de un registro debe tardar menos de 100 ms en el entorno de prueba documentado; requiere medición.

Los valores de 75 % de asistencia y 5 inasistencias máximas son ejemplos configurables, no un reglamento institucional. Los códigos empleados en las pruebas son ficticios.
