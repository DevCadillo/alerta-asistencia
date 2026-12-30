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

## Actividad 3: uso responsable de IA

```bash
cd src
python -m unittest -v test_validacion_asistencia test_componente
python pruebas_actividad2.py
```

- `src/validacion_asistencia.py`: validación de conteos.
- `docs/ia.md`, `docs/verificacion.md` y `docs/politica-ia.md`: registro, evidencia y política.

## Unidad 3: la IA como herramienta del ingeniero de software

### Objetivo

Usar inteligencia artificial de manera responsable en una tarea del proyecto: generar una propuesta, verificarla, corregir errores y documentar el proceso.

### Función desarrollada

`validar_conteos(asistencias, total_clases)`, en `src/validacion_asistencia.py`, devuelve `True` solo si ambos valores son enteros, el total es mayor que cero y las asistencias están entre 0 y el total. Rechaza booleanos, decimales, texto y valores nulos. `RegistroAsistencia` la utiliza antes de aceptar un registro.

### Ejecución (Python 3, sin librerías externas)

Desde la raíz del proyecto:

```bash
cd src
python demo_actividad2.py
python -m unittest -v test_validacion_asistencia test_componente pruebas_actividad3
python pruebas_actividad2.py
```

### Pruebas unitarias

| Archivo                                                | Qué comprueba                        | Resultado en el equipo del autor |
| ------------------------------------------------------ | ------------------------------------ | -------------------------------- |
| `test_validacion_asistencia.py` y `test_componente.py` | Función, registro y políticas        | 9 pruebas, OK                    |
| `pruebas_actividad2.py`                                | Comprobaciones de la unidad anterior | 9 comprobaciones correctas       |
| `pruebas_actividad3.py`                                | Casos de la función por categoría    | Pendiente                        |

### Documentos generados

- [Registro de uso de IA](docs/ia.md)
- [Verificación](docs/verificacion.md)
- [Política de uso responsable](docs/politica-ia.md)

### Declaración de uso de IA

En esta unidad se utilizó Claude como asistente para generar código, pruebas y borradores de documentación. Lo ejecutado por el autor y lo pendiente se distinguen en los documentos anteriores.
