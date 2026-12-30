# Política de uso responsable de inteligencia artificial

## 1. Objetivo

Establecer reglas para el uso responsable, ético y seguro
de herramientas de inteligencia artificial durante el desarrollo
y mantenimiento del proyecto alerta-asistencia.

## 2. Alcance

Esta política se aplica a todas las etapas del proyecto:

- Análisis de requisitos.
- Diseño de software.
- Implementación de código.
- Pruebas automatizadas.
- Documentación.
- Mantenimiento y refactorización.

## 3. Usos permitidos

Se permite utilizar herramientas como ChatGPT y Claude para:

- Consultar conceptos de ingeniería de software.
- Proponer soluciones y alternativas de diseño.
- Generar borradores de código.
- Identificar posibles errores.
- Sugerir pruebas unitarias.
- Mejorar la documentación.
- Proponer refactorizaciones.

Toda propuesta debe ser revisada antes de su incorporación.

## 4. Usos prohibidos

No se permite compartir con herramientas de IA:

- Contraseñas y credenciales de acceso.
- Tokens y claves de API.
- Información personal de estudiantes.
- Datos académicos confidenciales.
- Archivos institucionales sin autorización.
- Información sensible de bases de datos.

Tampoco se permite incorporar código generado sin comprender
su funcionamiento ni verificar sus resultados.

## 5. Clasificación del riesgo

| Nivel | Actividad                                                   | Verificación requerida                                                       |
| ----- | ----------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Bajo  | Explicaciones conceptuales y documentación.                 | Lectura y revisión del contenido.                                            |
| Medio | Generación de funciones y refactorización.                  | Revisión del código y pruebas unitarias.                                     |
| Alto  | Autenticación, seguridad y tratamiento de datos personales. | Revisión exhaustiva, pruebas de seguridad y autorización cuando corresponda. |

## 6. Protocolo de verificación

Antes de aceptar una propuesta generada por IA se debe:

1. Comprender el problema que se pretende resolver.
2. Revisar el código o contenido generado.
3. Comprobar que las funciones y dependencias existan.
4. Ejecutar pruebas normales, límite e inválidas.
5. Verificar que no se introduzcan vulnerabilidades.
6. Revisar los cambios mediante Git.
7. Registrar la decisión de aceptación, modificación o descarte.

## 7. Uso de agentes de programación

Cuando se utilice un agente de programación con capacidad
para modificar archivos o ejecutar comandos, se deberá:

- Trabajar en una rama independiente.
- Limitar los permisos del agente.
- Revisar las modificaciones realizadas.
- Evitar la ejecución de comandos destructivos sin autorización.
- Ejecutar las pruebas antes de integrar los cambios.
- Conservar un historial de las modificaciones mediante Git.

## 8. Transparencia y declaración de uso

Toda intervención relevante de inteligencia artificial deberá
registrarse en el archivo docs/ia.md, indicando:

- Herramienta utilizada.
- Tarea realizada.
- Instrucción proporcionada.
- Verificación efectuada.
- Decisión tomada.

El uso de IA debe declararse también en la documentación
académica y en los Pull Requests cuando corresponda.

## 9. Responsabilidades

El desarrollador es responsable de:

- Verificar la exactitud del código generado.
- Proteger la información del proyecto.
- Garantizar el cumplimiento de los requisitos.
- Revisar la calidad y seguridad de las propuestas.
- Declarar el uso de herramientas de IA.
- Asumir la responsabilidad sobre los resultados finales.

La inteligencia artificial no sustituye el criterio profesional
ni la responsabilidad del ingeniero de software.

## 10. Revisión y actualización de la política

Esta política deberá revisarse al finalizar cada etapa importante
del proyecto, cuando se incorpore una nueva herramienta de IA
o cuando se identifique un nuevo riesgo.

Cualquier modificación deberá documentarse mediante Git.

## 11. Compromiso personal

Me comprometo a utilizar la inteligencia artificial como una
herramienta de apoyo para mejorar mi productividad y aprendizaje,
sin delegar completamente las decisiones de ingeniería.

Considero que la calidad del software depende de la capacidad
del desarrollador para comprender, revisar, probar y justificar
cada solución incorporada al proyecto.

---

Responsable: Benjamin Cadillo.

Proyecto: alerta-asistencia.

Maestría en Ingeniería de Software con Inteligencia Artificial.

Posgrado UPEA - Gestión 2026.


## Documentacion de las actividades anteriores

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
