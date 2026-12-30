# Política de uso responsable de IA

**Proyecto:** alerta temprana de baja asistencia académica. **Aplica a:** toda persona que contribuya al repositorio.

## 1. Herramientas autorizadas y tareas permitidas
- **Autorizadas:** Claude, ChatGPT y Gemini. Otra herramienta se añade aquí antes de usarla.
- **Permitido:** explicar y proponer código, generar pruebas, refactorizar, documentar y crear diagramas PlantUML.
- **Prohibido:** decidir sanciones sobre estudiantes o presentar umbrales inventados como normas institucionales.

## 2. Clasificación de riesgos

| Riesgo | Ejemplos | Condición para integrar |
|---|---|---|
| Bajo | Documentación, diagramas | Revisión del autor |
| Medio | Validaciones, cálculo de asistencia, reglas de alerta | Revisión y pruebas |
| Alto | Autenticación, seguridad, datos personales | Revisión, pruebas y aprobación de otra persona |

Ante la duda se aplica el nivel superior. Los valores 75 % y 5 faltas son ejemplos.

## 3. Información que no se comparte
- Nombres, cédulas, matrículas, contactos, notas o asistencias de estudiantes reales.
- Contraseñas, claves, tokens y archivos `.env`.
- Información institucional confidencial o código sin permiso para compartirlo.

Se usan datos ficticios, como E001. Si se comparte algo prohibido, se detiene el uso, se informa al responsable y se cambian las credenciales expuestas.

## 4. Verificación obligatoria
1. Leer el cambio con `git diff` y poder explicarlo.
2. Probar casos normales, límite e inválidos.
3. Ejecutar en `src/` todas las pruebas; no se integra con fallos.
4. Comprobar en la documentación oficial las funciones desconocidas.

```bash
python -m unittest -v test_validacion_asistencia test_componente pruebas_actividad3
python pruebas_actividad2.py
```

## 5. Registro y declaración
- Cada uso se anota en `docs/ia.md`: herramienta, tarea, instrucción, verificación y decisión, incluido lo descartado.
- Se distingue lo propuesto por la IA de lo ejecutado por la persona. Lo no comprobado se marca como pendiente.
- Cada pull request declara qué contenido se generó con IA.

## 6. Responsabilidad y revisión de la política
Quien integra el cambio responde por él, aunque lo haya generado una IA. Benjamin, autor del proyecto, revisa esta política al cerrar cada módulo, al incorporar una herramienta o después de un incidente.
