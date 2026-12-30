# Glosario de diseño

## Principios
- Cohesión: que las operaciones de una clase estén relacionadas con un mismo propósito.
- Acoplamiento: grado de dependencia entre componentes; conviene reducir dependencias innecesarias.
- Responsabilidad única (SRP): una clase debería tener un solo motivo de cambio.
- Abierto/cerrado (OCP): permitir nuevas variantes sin reescribir la lógica estable.
- Liskov (LSP): una implementación que sustituya a otra debe conservar el contrato esperado.
- Segregación de interfaces (ISP): ofrecer contratos pequeños que no obliguen a implementar operaciones inútiles.
- Inversión de dependencias (DIP): la lógica principal depende de contratos, no de detalles concretos.

## Patrones
- Strategy: intercambiar la forma de ejecutar una operación mediante implementaciones independientes.
- Observer: avisar a los suscriptores cuando ocurre un evento sin conocer sus detalles.
- Factory Method: delegar la elección del objeto concreto a un método de creación redefinible.
- Adapter: traducir una interfaz incompatible a otra que el cliente pueda utilizar.
- Decorator: añadir comportamiento envolviendo un objeto sin alterar su clase original.
- Repository: ofrecer operaciones de acceso a registros sin exponer cómo se almacenan.

## Código limpio
- Nombres que revelan la intención: nombrar según el propósito, no con letras ambiguas.
- Funciones pequeñas: resolver una operación concreta por función.
- Manejo claro de errores: rechazar entradas inválidas y explicar la causa.
- Comentarios que explican el porqué: documentar decisiones no evidentes, no repetir instrucciones.
- camelCase: primera palabra minúscula y siguientes con inicial mayúscula, ejemplo totalClases.
- PascalCase: cada palabra comienza con mayúscula, ejemplo RegistroAsistencia.
- snake_case: palabras minúsculas separadas por guiones bajos, ejemplo total_clases.
- UPPER_SNAKE_CASE: palabras mayúsculas separadas por guiones bajos, ejemplo PORCENTAJE_MINIMO.
- kebab-case: palabras separadas por guiones, ejemplo alerta-asistencia; útil para repositorios, no para identificadores Python.

## POO
- POO: organizar el programa mediante objetos que reúnen estado y comportamiento.
- Clase: definición de las características y operaciones de un tipo de objeto.
- Atributo: dato que describe el estado de una clase u objeto.
- Método: operación asociada a una clase u objeto.
- Constructor: mecanismo que prepara un objeto; en Python __init__ inicializa sus atributos.
- Destructor: mecanismo de finalización; en Python __del__ puede ejecutarse al finalizar un objeto, sin garantizar cuándo.
- Objeto: instancia concreta de una clase con su propio estado.
- Abstracción: mostrar las operaciones necesarias ocultando detalles de implementación.
- Encapsulamiento: controlar el acceso al estado mediante una interfaz; en Python el prefijo _ indica uso interno por convención.
- Herencia: definir una clase a partir de otra y especializar su comportamiento.
- Polimorfismo: utilizar una operación común con objetos que responden de maneras distintas.

## Aplicación al proyecto
- SRP: RegistroAsistencia valida datos, RepositorioAsistencia almacena y ServicioAsistencia coordina.
- Strategy y polimorfismo: ambas políticas implementan evaluar(registro) sin exigir una clase base.
- Repository: el servicio solicita registros sin conocer el diccionario interno.
- Encapsulamiento: los atributos internos usan _ y codigo se expone con una propiedad.
- OCP: una nueva política que cumpla el contrato puede inyectarse sin editar el servicio.
- No se usa destructor: no hay recursos externos que cerrar. Tampoco herencia explícita, pues el contrato es estructural.
- Observer, Factory Method, Adapter y Decorator no se implementan: no hay suscriptores, familias de creación, interfaces incompatibles ni comportamientos envolventes que lo justifiquen.
- Convención Python: clases PascalCase; funciones, métodos y variables snake_case; constantes UPPER_SNAKE_CASE.

Lectura de apoyo: Ticonipa Cheje, V. H. (s. f.). *Pensando en objetos con el lenguaje de programación Python* (Vol. 1), temas 1 y 4–8. Las definiciones son paráfrasis de estudio y síntesis de diseño; revisarlas y expresarlas personalmente antes de entregar.
