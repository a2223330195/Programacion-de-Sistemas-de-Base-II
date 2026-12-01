# LexQuimica 2.0 - Compilador e Intérprete Completo

Compilador e intérprete educativo para **LexQuimica**, un lenguaje de dominio específico que combina programación estructurada (tipos estáticos, funciones recursivas, control de flujo y ámbitos anidados) con la validación semántica y evaluación en tiempo de ejecución de **nomenclatura química sistemática (IUPAC)** (cálculo automático de fórmulas moleculares y masa molar en g/mol).

## Información del Curso

* **Materia:** Programación de Sistemas de Base 2
* **Institución:** Universidad Autónoma de Tamaulipas — Facultad de Ingeniería Arturo Narro Siller (Campus Tampico)
* **Grupo:** 9°N
* **Semestre:** 2026-3
* **Profesor:** Dr. Dante Adolfo Muñoz Quintero

## Integrantes del Equipo

| Nombre | Matrícula | Rol Principal |
| :--- | :---: | :--- |
| Pérez Castán Alejandro Emmanuel | 2223330182 | Gramática ANTLR4, Parser y AST |
| Sánchez García Gael Antonio | 2223330195 | Análisis Semántico, Tabla de Símbolos e Integración |
| Alejandre Mar Sergio Adrián | 2223330133 | Intérprete Directo, Motor Químico y Suite de Pruebas |

## Descripción del Lenguaje

LexQuimica extiende el analizador léxico desarrollado en el semestre anterior hacia un pipeline de compilación completo de cuatro fases. Los programas fuente utilizan extensión `.txt` y permiten declarar variables tipadas (`int`, `float`, `string`, `bool`, `compuesto`), definir funciones con parámetros y retorno, utilizar estructuras de control (`if`/`else`, `while`), construir compuestos inorgánicos (óxidos, hidróxidos e hidruros) y consultar propiedades químicas mediante funciones integradas (`formula`, `masa_molar`, `es_metal`, `elemento_de`, `funcion_de`).

### Ejemplo de Código

```text
func calcular_gramos(compuesto c, float moles) : float {
    return masa_molar(c) * moles;
}

compuesto muestra = tri oxido de di hierro;
float gramos = calcular_gramos(muestra, 2.0);
print("Fórmula:", formula(muestra), "| Gramos:", gramos);
```

## Fases del Compilador (Pipeline)

1. **Fase 1 — Analizador Léxico (`QuimicaLexer`):** Tokeniza el archivo fuente en UTF-8, reconoce palabras reservadas, nomenclatura química, operadores, literales y captura identificadores inválidos o símbolos desconocidos.
2. **Fase 2 — Analizador Sintáctico y AST (`QuimicaParser`, `parser.py`, `ast_nodes.py`):** Valida la gramática libre de contexto con recuperación de errores de ANTLR4 y transforma el árbol de parseo en un Árbol de Sintaxis Abstracta (AST) tipado mediante el patrón *Visitor*.
3. **Fase 3 — Análisis Semántico y Tabla de Símbolos (`symbol_table.py`, `semantic_analyzer.py`, `utils.py`):** Administra una tabla de símbolos jerárquica con ámbitos anidados y *offsets*, valida declaraciones, alcances, firmas de funciones, compatibilidad de tipos y reglas químicas (metales vs. no metales y valencias IUPAC).
4. **Fase 4 — Intérprete Directo (`interpreter.py`):** Recorre el AST ejecutando expresiones, control de flujo, recursividad y cálculo de fórmulas y masas molares, con manejo de errores en tiempo de ejecución.

## Requisitos y Ejecución

### Prerrequisitos

* Python 3.10 o superior
* Runtime de ANTLR4 para Python (`antlr4-python3-runtime`)

```bash
pip install antlr4-python3-runtime
```

### Recompilar la Gramática (solo si se modifica `grammar/Quimica.g4`)

```bash
antlr4 -Dlanguage=Python3 -encoding utf-8 -visitor grammar/Quimica.g4 -o src/
```

### Ejecutar un Programa

```bash
# Ejecución básica
python src/main.py tests/valid/laboratorio_completo.txt

# Mostrar tokens y estructura del AST
python src/main.py tests/valid/quimica.txt --tokens --ast

# Exportar reporte completo a un archivo .txt
python src/main.py tests/valid/laboratorio_completo.txt -o tests/outputs/salida_demo.txt
```

### Ejecutar la Suite Automatizada de Pruebas (16 casos)

```bash
python tests/test_runner.py
```

## Estructura del Proyecto

```text
analizador-lexico-lexquimica/
├── README.md
├── LICENSE
├── .gitignore
├── grammar/
│   └── Quimica.g4                        # Especificación formal ANTLR4 (Lexer + Parser)
├── src/
│   ├── main.py                           # Pipeline integrado de 4 fases y CLI
│   ├── parser.py                         # Controlador Lexer/Parser y ASTBuilder (Visitor)
│   ├── ast_nodes.py                      # Definición de nodos del AST y formateador
│   ├── symbol_table.py                   # Tabla de símbolos jerárquica con ámbitos (scopes)
│   ├── semantic_analyzer.py              # Verificación de tipos, alcances, funciones y química
│   ├── interpreter.py                    # Intérprete directo del AST con entornos dinámicos
│   ├── errors.py                         # Sistema unificado de reporte de errores
│   ├── utils.py                          # Catálogo químico, validación IUPAC y masa molar
│   └── Quimica*.py                       # Clases generadas por ANTLR 4.13.2
├── tests/
│   ├── test_runner.py                    # Ejecutor automatizado (16/16 pruebas)
│   ├── valid/                            # 6 programas válidos de complejidad creciente
│   ├── invalid/                          # 7 programas con errores por fase (léxico a runtime)
│   └── outputs/                          # Archivos .txt de salida generados por el traductor
├── examples/                             # 3 programas educativos demostrativos
└── docs/
    ├── LexQuimica_Compilador_2026-3.pdf  # Reporte final de demostración funcional
    ├── architecture.png                  # Diagrama de arquitectura del compilador
    ├── grammar_diagram.png               # Diagrama jerárquico de la gramática
    └── design_decisions.md               # Decisiones técnicas y arquitectónicas
```

## Reporte Unificado de Errores

Todas las fases reportan errores con etiqueta de etapa, línea y columna exactas:

```text
[LEXER] Línea 1, Columna 1: Identificador inválido '123error'
[PARSER] Línea 1, Columna 24: Cerca de '{': missing ')' at '{'
[SEMANTIC] Línea 2, Columna 23: Error de tipo: operación '+' no permitida entre 'string' y 'int'.
[SEMANTIC] Línea 1, Columna 16: Error Químico: El no metal 'cloro' no puede formar hidróxidos.
[RUNTIME] Línea 3, Columna 29: División por cero en tiempo de ejecución.
```

## Resumen de Evolución (Base 1 vs. Base 2)

| Aspecto | Semestre 2026-1 (Base 1) | Semestre 2026-3 (Base 2) |
| :--- | :--- | :--- |
| **Alcance** | Solo analizador léxico | Compilador e intérprete completo (4 fases) |
| **Módulos clave** | `Quimica.g4`, `main.py` | + `parser.py`, `ast_nodes.py`, `symbol_table.py`, `semantic_analyzer.py`, `interpreter.py`, `errors.py`, `utils.py` |
| **Pruebas** | 1 válido, 2 inválidos | 6 válidos, 7 inválidos, 3 ejemplos y `test_runner.py` |
| **Salida** | Lista de tokens | Reporte por fase, Tabla de Símbolos, ejecución real y archivos `.txt` |
| **Documentación** | Reporte del lexer | Reporte completo del compilador + diagramas + `design_decisions.md` |

## Documentación Completa

Consulta `docs/LexQuimica_Compilador_2026-3.pdf` y `docs/design_decisions.md` para la especificación formal, arquitectura detallada, fragmentos de implementación y demostración funcional completa.
