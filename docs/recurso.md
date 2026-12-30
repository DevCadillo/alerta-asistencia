# Recurso complementario: principios de diseño SOLID

## Proyecto: Sistema de alerta temprana de baja asistencia académica

## 1. SOLID explicado en un minuto

**Autor:** Jhon | Software & Dev (@jhondotdev)

**Enlace:** https://www.tiktok.com/@jhondotdev/video/7707487010755284231

### ¿Qué explica?

Presenta los cinco principios SOLID como recomendaciones para organizar el software y facilitar su mantenimiento:

- S: Principio de responsabilidad única.
- O: Principio abierto/cerrado.
- L: Principio de sustitución de Liskov.
- I: Principio de segregación de interfaces.
- D: Principio de inversión de dependencias.

### Idea útil que me llevo

Comprendo que organizar correctamente las responsabilidades y dependencias permite reducir los problemas que aparecen cuando se modifica una funcionalidad.

En mi proyecto, separaría el registro de asistencia, los criterios de evaluación y el almacenamiento de datos para evitar que una sola clase asuma todas las responsabilidades.

### Contraste con las lecturas de la unidad

El tema 1 del material de Ticonipa Cheje relaciona la programación orientada a objetos con la modularidad, reutilización y facilidad de mantenimiento.

Sin embargo, considero necesario verificar que la aplicación de SOLID responda a necesidades reales, porque una separación excesiva de clases también puede complicar el diseño.

---

## 2. Principio abierto/cerrado (OCP)

**Autor:** Jhon | Software & Dev (@jhondotdev)

**Enlace:** https://www.tiktok.com/@jhondotdev/video/7707515673525701896

### ¿Qué explica?

Explica el principio abierto/cerrado utilizando como analogía la instalación de aplicaciones en un teléfono celular sin necesidad de reprogramar su sistema.

El principio propone diseñar componentes que permitan incorporar nuevos comportamientos sin modificar innecesariamente el código existente.

### Idea útil que me llevo

Aplicaría este principio mediante el patrón Strategy. En mi proyecto existen dos políticas de evaluación: una basada en el porcentaje de asistencia y otra basada en la cantidad de inasistencias.

Si posteriormente necesito incorporar otro criterio, podría crear una nueva política compatible sin modificar la lógica principal de ServicioAsistencia.

### Contraste con las lecturas de la unidad

El tema 8 de las lecturas aborda el polimorfismo, que permite utilizar una misma operación con diferentes implementaciones.

Considero que el principio abierto/cerrado no significa que nunca se deba modificar el código. Las correcciones de errores y modificaciones de requisitos pueden exigir cambios en las clases existentes.

---

## 3. Principio de sustitución de Liskov (LSP)

**Autor:** Jhon | Software & Dev (@jhondotdev)

**Enlace:** https://www.tiktok.com/@jhondotdev/video/7707520587685448967

### ¿Qué explica?

Presenta el principio de sustitución de Liskov mediante el ejemplo de un pingüino, que pertenece al grupo de las aves, pero no posee la capacidad de volar.

El ejemplo permite comprender que una relación de herencia incorrectamente diseñada puede ocasionar comportamientos incompatibles con las expectativas del programa.

### Idea útil que me llevo

En mi proyecto, las políticas PoliticaPorcentaje y PoliticaInasistencias deben poder utilizarse de manera intercambiable desde ServicioAsistencia.

Ambas deben respetar el contrato de la operación evaluar(registro), devolver un estado válido y evitar comportamientos inesperados.

### Contraste con las lecturas de la unidad

Los temas 6 y 8 del material de Ticonipa Cheje desarrollan los conceptos de herencia y polimorfismo.

Mi reflexión es que no basta con tener métodos del mismo nombre. También es necesario comprobar que las implementaciones respeten el comportamiento esperado.

En Python, este principio también puede aplicarse mediante contratos compatibles, sin necesidad de utilizar herencia explícita.

---

## Reflexión final

Los recursos complementarios permiten relacionar los principios SOLID con situaciones cotidianas y comprender su utilidad en proyectos reales.

En el sistema de alerta temprana de baja asistencia académica, estos principios orientan la separación de responsabilidades, la incorporación de nuevas políticas de evaluación y la reducción del acoplamiento entre componentes.

Su aplicación debe responder a las necesidades concretas del proyecto, evitando introducir complejidad innecesaria.

## Bibliografía de contraste

Ticonipa Cheje, V. H. (s. f.). _Pensando en objetos con el lenguaje de programación Python_ (Vol. 1). Temas 1, 6 y 8.
