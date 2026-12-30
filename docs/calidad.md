# Calidad del componente — ISO/IEC 25010:2023

Alcance: prototipo de evaluación de asistencia con datos ficticios. Los siguientes umbrales son criterios propuestos, no mediciones ya realizadas.

| Característica | Justificación | Indicador | Umbral | Evidencia / estado |
|---|---|---|---|---|
| Adecuación funcional | Una alerta debe corresponder a los criterios establecidos. | Casos de cálculo y alertas aprobados / casos definidos. | 100 % | Registrar ejecución real de pytest. |
| Fiabilidad | Los conteos inválidos no deben generar resultados incorrectos. | Casos inválidos rechazados / casos inválidos definidos. | 100 % | Registrar ejecución real de pytest. |
| Mantenibilidad | Las reglas deben poder cambiar sin romper comportamientos anteriores. | Pruebas de regresión aprobadas después de refactorizar / total. | 100 % | Registrar ejecución y commits TDD. |
| Eficiencia de desempeño | La evaluación individual debe responder en un tiempo razonable. | Máximo tiempo por evaluación de una muestra de 1000 registros ficticios, en entorno identificado. | < 100 ms | Pendiente de medir; no declarar cumplimiento sin medición. |

No se evalúan las demás características por el alcance del prototipo. Las pruebas unitarias no equivalen a una certificación ISO ni demuestran la calidad de un sistema en producción.
