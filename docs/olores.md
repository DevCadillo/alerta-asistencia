# Revisión de olores de la primera versión

La versión inicial generada para este ejercicio se conserva fuera de src en el paquete de trabajo. Primero debe registrarse en Git y después sustituirse por la versión final.

| Olor               | Antes                                                         | Después                                                                                 | Motivo                                                                                        |
| ------------------ | ------------------------------------------------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Números mágicos    | `registro.porcentaje() < 75` y `registro.inasistencias() > 5` | `registro.porcentaje() < self._minimo` y `registro.inasistencias() > self._maximo`      | Umbrales configurables con constantes descriptivas.                                           |
| Estado expuesto    | `self.asistencias = asistencias`                              | `self._asistencias = asistencias` y propiedad `codigo`                                  | Reduce modificaciones accidentales por clientes; el prefijo no garantiza privacidad absoluta. |
| Nombre ambiguo     | `r = self._repositorio.obtener(codigo)`                       | `registro = self._repositorio.obtener(codigo)`                                          | Hace explícita la entidad recuperada.                                                         |
| Error sin contexto | `return self._registros[codigo]`                              | `if codigo not in self._registros: raise ValueError(f"No existe el registro {codigo}")` | Informa al usuario del problema de dominio.                                                   |

Commit de refactorización para todos: `5020bb9` (mensaje previsto: Refactorizar umbrales estado y errores). Sustituir el marcador por el hash obtenido tras ejecutar el commit; no inventarlo.
