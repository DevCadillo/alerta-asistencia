# Benjamin Cadillo

# Sistema de alerta temprana de baja asistencia académica

Modelo iterativo-incremental; Scrum. El problema es el seguimiento tardío de inasistencias. Este componente orientado a objetos aplica Strategy y Repository con cinco clases y datos ficticios. No usa aprendizaje automático ni una base de datos persistente.

## Problema

La dificultad para realizar un seguimiento oportuno
de la asistencia estudiantil puede ocasionar que
los docentes no identifiquen a tiempo a los
estudiantes con inasistencias frecuentes.

## Objetivo

Desarrollar un sistema que permita calcular los
porcentajes de asistencia y generar alertas académicas.

## Modelo de proceso

Iterativo-incremental.

## Metodología de desarrollo

Scrum.

## Tecnologías

- Python
- Git
- GitHub

## Estado del proyecto

Prototipo inicial de evaluación de asistencia.

## Ejecución

python src/main.py

## Ejecución (Python 3, sin librerías externas)

```bash
python src/demo_actividad2.py
python src/pruebas_actividad2.py
```

El registro E001 tiene 12 asistencias en 20 clases (60 %). Ambas políticas generan ALERTA con los valores ilustrativos. El repositorio es temporal, en memoria.

## Diseño y documentación

- docs/clases.puml y docs/secuencia.puml: diagramas fuente; exportar PNG con PlantUML.
- docs/glosario.md, docs/justificacion.md, docs/olores.md, docs/ia.md y docs/recurso.md: documentación.
