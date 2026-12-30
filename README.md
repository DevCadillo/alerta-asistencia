# Benjamin Cadillo

# Sistema de alerta temprana de baja asistencia académica

## Problema

La dificultad para realizar un seguimiento oportuno
de la asistencia estudiantil puede ocasionar que
los docentes no identifiquen a tiempo a los
estudiantes con inasistencias frecuentes.

## Objetivo

Desarrollar un sistema que permita calcular los
porcentajes de asistencia y generar alertas
académicas.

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

# Sistema de Alerta Temprana de Baja Asistencia Académica

## Información académica

- Universidad: Universidad Pública de El Alto (UPEA).
- Programa: Maestría en Ingeniería de Software con Inteligencia Artificial.
- Módulo: Fundamentos Avanzados de la Ingeniería de Software.
- Autor: Benjamin Cadillo.
- Gestión: 2026.

## 1. Descripción del proyecto

El proyecto alerta-asistencia es un prototipo desarrollado en Python
que permite identificar situaciones de baja asistencia académica
mediante políticas configurables de evaluación.

Su finalidad es apoyar el seguimiento académico y la identificación
temprana de estudiantes que requieren atención.

## 2. Funcionalidades

- Registro de asistencia académica.
- Validación de cantidades de asistencias y clases.
- Cálculo del porcentaje de asistencia.
- Cálculo de inasistencias.
- Evaluación mediante políticas configurables.
- Combinación de múltiples criterios de alerta.
- Almacenamiento de registros en memoria.
- Pruebas unitarias y de regresión.

## 3. Tecnologías utilizadas

- Python.
- Pytest.
- Unittest.
- Git y GitHub.
- Visual Studio Code.
- PlantUML.
- ChatGPT y Claude como herramientas de apoyo.

## 4. Diseño y arquitectura

El componente aplica programación orientada a objetos,
separación de responsabilidades, alta cohesión y bajo acoplamiento.

### Principios SOLID aplicados

- SRP: responsabilidad única.
- OCP: abierto/cerrado.
- DIP: inversión de dependencias mediante inyección de colaboradores.

### Patrones de diseño

- Strategy: intercambio de políticas de evaluación.
- Repository: separación del almacenamiento de registros.

### Diagrama de clases

![Diagrama de clases](docs/diagramas/clases.png)

### Diagrama de secuencia

![Diagrama de secuencia](docs/diagramas/secuencia.png)

## 5. Estructura del repositorio

    alerta-asistencia/
    ├── src/
    │   ├── componente.py
    │   └── validacion_asistencia.py
    ├── tests/
    │   ├── test_politica_combinada.py
    │   └── test_componente_final.py
    ├── docs/
    │   ├── diagramas/
    │   ├── decisiones/
    │   ├── ficha.md
    │   ├── justificacion.md
    │   ├── ia.md
    │   ├── politica-ia.md
    │   ├── tdd.md
    │   └── calidad.md
    ├── pytest.ini
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## 6. Instalación

Clonar el repositorio:

    git clone https://github.com/DevCadillo/alerta-asistencia.git

Ingresar al proyecto:

    cd alerta-asistencia

Crear un entorno virtual:

    python -m venv .venv

Activar el entorno virtual desde Git Bash en Windows:

    source .venv/Scripts/activate

Instalar las dependencias:

    python -m pip install -r requirements.txt

## 7. Ejecución de las pruebas

Ejecutar todas las pruebas automatizadas:

    python -m pytest -v

Las pruebas verifican casos normales, valores límite,
datos inválidos, políticas de evaluación y regresiones.

## 8. Desarrollo dirigido por pruebas (TDD)

Durante el desarrollo de PoliticaCombinada se aplicó el ciclo:

1. Rojo: identificar un comportamiento que todavía no se cumple.
2. Verde: implementar la solución necesaria.
3. Refactorizar: mejorar la estructura sin alterar el comportamiento.

La evidencia se encuentra en:

[Registro TDD](docs/tdd.md)

## 9. Calidad del software

Se consideran las siguientes características del modelo
ISO/IEC 25010:2023:

| Característica          | Criterio de aceptación                  |
| ----------------------- | --------------------------------------- |
| Adecuación funcional    | 100 % de casos funcionales aprobados    |
| Fiabilidad              | Rechazo de entradas inválidas definidas |
| Mantenibilidad          | 100 % de pruebas de regresión aprobadas |
| Eficiencia de desempeño | Menos de 100 ms por evaluación          |

Los resultados deben verificarse mediante pruebas y mediciones reales.

[Documento de calidad](docs/calidad.md)

## 10. Control de versiones y colaboración

El proyecto utiliza Git y GitHub para gestionar su evolución
mediante ramas de trabajo, commits descriptivos y Pull Requests.

Las modificaciones se revisan y verifican antes de integrarse
en la rama principal.

## 11. Uso responsable de inteligencia artificial

Se utilizaron ChatGPT y Claude como herramientas de apoyo
para el aprendizaje, diseño, generación de propuestas,
documentación y revisión de código.

El autor es responsable de verificar las propuestas generadas
y de los resultados incorporados al proyecto.

- [Registro del uso de IA](docs/ia.md)
- [Política de uso de IA](docs/politica-ia.md)

## 12. Documentación complementaria

- [Ficha del proyecto conductor](docs/ficha.md)
- [Justificación del diseño](docs/justificacion.md)
- [Diagramas UML](docs/diagramas/)
- [Registro de decisiones arquitectónicas](docs/decisiones/)
- [Evaluación de calidad](docs/calidad.md)

## 13. Alcance y limitaciones

El proyecto constituye un prototipo académico. Actualmente
utiliza almacenamiento en memoria y datos de prueba.

Los umbrales de asistencia son configurables y no representan
necesariamente un reglamento institucional oficial.

## 14. Conclusión

Este proyecto integra los conocimientos adquiridos durante
las cuatro unidades del módulo, aplicando fundamentos de
ingeniería de software, programación orientada a objetos,
inteligencia artificial, pruebas automatizadas y calidad.

---

Desarrollado por Benjamin Cadillo.

Maestría en Ingeniería de Software con Inteligencia Artificial.

Posgrado UPEA - 2026.


## Documentacion de las actividades anteriores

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
