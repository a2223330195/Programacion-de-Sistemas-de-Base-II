# Decisiones de Diseño — LexQuimica 2.0

Este documento registra las principales decisiones técnicas tomadas durante la evolución de **LexQuimica** desde un analizador léxico (Base 1) hacia un compilador e intérprete completo de cuatro fases (Base 2).

## 1. Conservación y Extensión de ANTLR4 en Python 3

* **Decisión:** Mantener ANTLR 4.13.2 como generador del analizador léxico y sintáctico (`grammar/Quimica.g4`) activando las banderas `-visitor` y `-encoding utf-8`.
* **Justificación:** Preserva la compatibilidad con el proyecto del semestre anterior, garantiza recuperación automática de errores sintácticos (*Panic Mode* y recuperación a nivel de frase) y resuelve un defecto detectado en Windows donde los caracteres acentuados (`óxido`, `hidróxido`) se corrompían al compilar sin UTF-8 explícito.

## 2. Separación entre Árbol de Parseo (ANTLR) y AST Propio

* **Decisión:** Introducir `src/ast_nodes.py` (basado en `@dataclass`) y `ASTBuilder(QuimicaVisitor)` en `src/parser.py` para desacoplar las fases posteriores del árbol concreto de ANTLR.
* **Justificación:** El árbol concreto contiene nodos auxiliares de gramática y delimitadores innecesarios para las fases posteriores. Un AST limpio simplifica el análisis semántico, la depuración (`format_ast`) y el intérprete directo.

## 3. Regla de Separación de Tokens Químicos (*Maximal Munch*)

* **Decisión:** Mantener los prefijos numéricos (`mono`..`hepta`), funciones (`oxido`, `hidroxido`, `hidruro`), conector (`de`) y elementos (`hierro`..`cloro`) como tokens independientes separados por espacio (ej. `tri oxido de di hierro`).
* **Justificación:** Evita la ambigüedad producida por la regla de coincidencia más larga (*Maximal Munch*) frente a identificadores genéricos (`ID`), manteniendo la gramática determinista y libre de conflictos léxicos.

## 4. Tabla de Símbolos Jerárquica con Declaración Tipada y Compatibilidad Retroactiva

* **Decisión:** Implementar `SymbolTable` mediante una cadena de objetos `Scope` enlazados a su ámbito padre, almacenando categoría, tipo, nivel de anidamiento y *offset* en bytes. Se soporta tanto declaración explícita (`int x = 10;`, `compuesto c = ...;`) como asignación implícita en el ámbito actual (`sustancia_A = tri oxido de di hierro;`).
* **Justificación:** Permite cumplir íntegramente con el manejo de alcances anidados, *shadowing*, detección de redeclaraciones y chequeo estricto de tipos, al tiempo que conserva compatibilidad total con los archivos `.txt` heredados de Base 1 (`tests/valid/quimica.txt`).

## 5. Doble Capa de Validación Semántica (Lenguaje + Dominio Químico)

* **Decisión:** Además de las reglas estándar de compiladores (variables no declaradas, redeclaraciones, aridad de funciones, compatibilidad de tipos en operadores y `return`, prohibición de asignar a funciones), `SemanticAnalyzer` consulta `utils.validar_compuesto_quimico`.
* **Justificación:** Aprovecha la identidad educativa de LexQuimica para detectar errores químicos reales en tiempo de compilación (ej. no metales formando hidróxidos o valencias/prefijos incompatibles con el elemento).

## 6. Intérprete Directo del AST

* **Decisión:** Implementar un intérprete directo basado en el patrón *Visitor* (`src/interpreter.py`) con entornos dinámicos (`RuntimeEnv`), control de profundidad recursiva, límite anti-bucles infinitos y evaluación química real (fórmulas moleculares y masas molares).
* **Justificación:** La especificación del curso establece como alternativa oficial el intérprete directo del AST, permitiendo verificar resultados reales inmediatamente y manejar errores en tiempo de ejecución (como división por cero). La generación de código intermedio (TAC) y optimizaciones se documentan como trabajo futuro.

## 7. Sistema Unificado de Errores (`ErrorReporter`)

* **Decisión:** Centralizar todos los diagnósticos en `src/errors.py` bajo un formato homogéneo `[FASE] Línea X, Columna Y: mensaje`.
* **Justificación:** Permite acumular múltiples errores dentro de una misma fase antes de detener el pipeline, evitando fallos abruptos y facilitando las pruebas automatizadas en `tests/test_runner.py`.
