# Evidencia TDD — política combinada

Regla nueva: ALERTA si alguna política detecta incumplimiento; REGULAR si ninguna lo detecta. Una política combinada vacía debe rechazarse con ValueError.

| Etapa | Resultado esperado | Commit y resultado real |
|---|---|---|
| Primer rojo | 4 fallos porque la clase no existe | Completar con captura y hash real |
| Primer verde | 4 pruebas aprobadas | Completar con captura y hash real |
| Segundo rojo | 4 pasan, 1 falla por ausencia de validación | Completar con captura y hash real |
| Segundo verde | 5 pruebas aprobadas | Completar con captura y hash real |
| Refactorización | 5 pruebas aprobadas tras usar any | Completar con captura y hash real |

Si la ejecución real difiere, registrar la diferencia y la corrección. No alterar las pruebas para hacerlas pasar artificialmente.
