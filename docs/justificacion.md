# Justificación de patrones

| Patrón | Problema del proyecto | Por qué este patrón | Alternativas descartadas |
|---|---|---|---|
| Strategy | Evaluar por porcentaje o por cantidad de faltas sin modificar el servicio. | Cada política ofrece evaluar(registro); el servicio recibe la elegida. No conviene si existe una sola regla fija. | Un if por tipo en el servicio obliga a editarlo con cada política nueva; una función simple sería suficiente para una regla única. |
| Repository | Evitar que la evaluación dependa de la estructura de almacenamiento. | guardar y obtener ocultan el diccionario; permite sustituir el almacenamiento por otro compatible. No conviene añadir una capa si no se necesita recuperar registros. | Acceso directo al diccionario mezcla persistencia y reglas; una base de datos ahora añade complejidad sin necesidad. |

El repositorio es en memoria: no conserva datos al cerrar el programa. Los umbrales son ejemplos, no normas institucionales.
