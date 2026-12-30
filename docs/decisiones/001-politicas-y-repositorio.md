# ADR 001 — Separar las políticas de asistencia y el almacenamiento

## Contexto
El componente debe evaluar registros con distintos criterios sin mezclar su lógica con el acceso a datos.

## Decisión
Utilizar Strategy para intercambiar políticas de porcentaje e inasistencias y Repository para concentrar el acceso a registros en memoria. La política combinada delega en las políticas existentes y activa una alerta si cualquiera detecta incumplimiento.

## Alternativas
- Una única función con múltiples condicionales: más simple inicialmente, pero añade reglas al mismo lugar y dificulta probarlas por separado.
- Una base de datos desde el inicio: aporta persistencia, pero no es necesaria para este prototipo y aumenta el alcance.

## Consecuencias
Las reglas pueden probarse y extenderse de manera independiente; el servicio no necesita conocer la implementación concreta. El repositorio en memoria no conserva los datos entre ejecuciones. Los umbrales son configurables y se documentan como ejemplos.
