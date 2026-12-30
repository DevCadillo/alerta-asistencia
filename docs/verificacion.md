# Verificación

## 1. Objetivo
Comprobar que la validación de asistencias generada con IA acepta datos válidos, rechaza datos inválidos y no altera las comprobaciones existentes.

## 2. Clasificación del riesgo
**Medio (propuesta, pendiente de confirmar).** Un error puede omitir o generar una alerta sobre un estudiante. Se usan datos ficticios y el cambio no toca autenticación.

Los umbrales 75 % y 5 faltas son valores de ejemplo.

## 3. Casos normales

| Entrada (asistencias, total) o situación | Esperado | Resultado en mi equipo |
|---|---|---|
| (12, 20) | Válido; 60 %, ALERTA | OK |
| (15, 20) | REGULAR | OK |

## 4. Casos límite

| Entrada o situación | Esperado | Resultado en mi equipo |
|---|---|---|
| (0, 20), (20, 20), (1, 1) | Válido | OK |
| (14, 20) con máximo de 5 faltas | ALERTA | OK |
| (15, 20) con mínimo 75 % y máximo 5 faltas | REGULAR | OK |

## 5. Entradas inválidas

| Entrada | Esperado | Resultado en mi equipo |
|---|---|---|
| (21, 20), (-1, 20), (0, 0) | Rechazo | OK |
| (12.5, 20), ("12", 20), (12, None) | Rechazo | OK |
| (True, 20), (1, True) | Rechazo | OK |
| Mínimo o máximo de política inválidos | ValueError | OK |

## 6. Resultados obtenidos (en mi equipo)

| Ejecución | Resultado |
|---|---|
| `test_validacion_asistencia` y `test_componente` | 9 pruebas, OK |
| `pruebas_actividad2.py` | 9 comprobaciones correctas |
| `pruebas_actividad3` | **[PENDIENTE]** |

## 7. Errores identificados

| Error | Cómo se detectó | Estado |
|---|---|---|
| El código original aceptaba decimales y booleanos, entre otros tipos inválidos | Pruebas ejecutadas por Claude en su entorno (7 FAIL y 7 ERROR en subcasos) | Corregido |
| `ModuleNotFoundError: test_componente` | Mi primera ejecución | Resuelto: la siguiente ejecución dio 9 OK |
| `ModuleNotFoundError: pruebas_actividad3` | Ejecuté desde la raíz y no desde `src/` | **[PENDIENTE de repetir]** |

**[PENDIENTE]** Reproducir en mi equipo el fallo del código original.

## 8. Correcciones aplicadas
- Se comprueba el tipo exacto de asistencias y total de clases.
- La validación de conteos se trasladó a `validar_conteos`, usada por `RegistroAsistencia`.
- Se validan el código y los umbrales de las políticas.

## 9. Conclusión
Las 9 pruebas y las 9 comprobaciones anteriores pasaron en mi equipo. La verificación de `pruebas_actividad3.py` sigue **[PENDIENTE]**, por lo que todavía no se da por cerrada.
