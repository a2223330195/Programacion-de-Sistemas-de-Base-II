# LexQuimica 2.0 - Compilador e Intérprete para Nomenclatura Química Sistemática

Compilador e intérprete educativo para **LexQuimica**, un lenguaje de dominio específico que combina programación estructurada (tipos estáticos, funciones recursivas, control de flujo y ámbitos anidados) con la validación semántica y evaluación en tiempo de ejecución de un subconjunto educativo de **nomenclatura química sistemática (IUPAC)** (7 elementos, 3 tipos de compuestos inorgánicos y 7 prefijos multiplicativos, con cálculo automático de fórmulas moleculares y masa molar en g/mol).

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

LexQuimica 2.0 extiende el analizador léxico desarrollado en el semestre anterior hacia un pipeline de cuatro fases. Los programas fuente utilizan extensión `.txt` en UTF-8 y permiten declarar variables tipadas (`int`, `float`, `string`, `bool`, `compuesto`), definir funciones con parámetros y retorno, utilizar estructuras de control (`if`/`else`, `while`), construir compuestos inorgánicos (óxidos, hidróxidos e hidruros) y consultar propiedades químicas mediante funciones integradas (`formula`, `masa_molar`, `es_metal`, `elemento_de`, `funcion_de`, `a_float`, `a_int`).

Por indicación del profesor, la generación de código intermedio y la optimización de código quedaron fuera del alcance de esta entrega; en su lugar, el backend se resolvió mediante un intérprete directo sobre el AST.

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

1. **Fase 1 — Analizador Léxico (`QuimicaLexer`):** Tokeniza el archivo fuente en UTF-8, reconoce palabras reservadas, vocabulario químico, operadores y literales, y captura identificadores inválidos o símbolos desconocidos.
2. **Fase 2 — Analizador Sintáctico y AST (`QuimicaParser`, `parser.py`, `ast_nodes.py`):** Valida la gramática libre de contexto con recuperación de errores de ANTLR4 y traduce el árbol de parseo a un Árbol de Sintaxis Abstracta (AST) tipado mediante el patrón *Visitor*.
3. **Fase 3 — Análisis Semántico y Tabla de Símbolos (`symbol_table.py`, `semantic_analyzer.py`, `utils.py`):** Administra una tabla de símbolos jerárquica con ámbitos anidados y *offsets*, valida declaraciones, alcances, firmas de funciones, compatibilidad de tipos y reglas químicas educativas (metales vs. no metales y valencias).
4. **Fase 4 — Intérprete Directo (`interpreter.py`):** Recorre el AST ejecutando expresiones, control de flujo, recursividad y cálculo de fórmulas y masas molares, con manejo de errores en tiempo de ejecución.

## Requisitos y Ejecución

### Para ejecutar el compilador y las pruebas

* Python 3.10 o superior (probado en Python 3.13)
* Runtime de ANTLR4 para Python (`antlr4-python3-runtime`)

```bash
pip install -r requirements.txt  # antlr4-python3-runtime==4.13.2
```

### Solo si se modifica `grammar/Quimica.g4` (regenerar el parser)

Los archivos generados (`src/Quimica*.py`) ya se incluyen en el repositorio. Solo si se edita la gramática se requiere tener instalada la herramienta CLI de ANTLR 4.13.2 (y Java JDK):

```bash
antlr4 -Dlanguage=Python3 -encoding utf-8 -visitor -Xexact-output-dir grammar/Quimica.g4 -o src/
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

### Ejecutar la Suite Automatizada de Pruebas (17 casos)

```bash
python tests/test_runner.py
```

El script `tests/test_runner.py` ejecuta los 17 archivos (6 pruebas válidas, 3 ejemplos educativos y 8 casos inválidos), verifica automáticamente el código de salida (`0` o `1`) y, en los casos con error, la etiqueta de fase esperada (`[LEXER]`, `[PARSER]`, `[SEMANTIC]` o `[RUNTIME]`), exportando cada reporte en `tests/outputs/`. La exactitud de los valores numéricos y fórmulas impresas se verifica directamente sobre dichos reportes.

## Estructura del Proyecto

```text
analizador-lexico-lexquimica/
├── README.md
├── LICENSE
├── requirements.txt                      # Dependencia fijada (antlr4-python3-runtime==4.13.2)
├── .gitignore
├── grammar/
│   └── Quimica.g4                        # Especificación formal ANTLR4 (Lexer + Parser)
├── src/
│   ├── main.py                           # Pipeline integrado de 4 fases y CLI
│   ├── parser.py                         # Controlador Lexer/Parser y ASTBuilder (Visitor)
│   ├── ast_nodes.py                      # Definición de nodos del AST y formateador
│   ├── symbol_table.py                   # Tabla de símbolos jerárquica con ámbitos (scopes)
│   ├── semantic_analyzer.py              # Verificación de tipos, alcances, funciones y química
│   ├── interpreter.py                    # Intérprete directo del AST con entornos de ejecución
│   ├── errors.py                         # Sistema unificado de reporte de errores
│   ├── utils.py                          # Catálogo químico, validación IUPAC y masa molar
│   └── Quimica*.py                       # Clases generadas por ANTLR 4.13.2
├── tests/
│   ├── test_runner.py                    # Ejecutor automatizado (17/17 pruebas)
│   ├── valid/                            # 6 programas válidos de complejidad creciente
│   ├── invalid/                          # 8 programas con errores por fase (léxico a runtime)
│   └── outputs/                          # Archivos .txt de salida generados por el traductor
├── examples/                             # 3 programas educativos demostrativos
└── docs/
    ├── Reporte_Final_LexQuimica_Compilador_2026-3.pdf  # Reporte final de demostración funcional (entregable)
    ├── architecture.png                  # Diagrama de arquitectura del compilador
    ├── grammar_diagram.png               # Diagrama jerárquico de la gramática
    ├── design_decisions.md               # Decisiones técnicas y arquitectónicas
    ├── capturas/                         # Evidencias de ejecución en terminal
    └── version_base1/                    # Respaldo histórico del analizador léxico (2026-1)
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

## Documentación

Consulta `docs/Reporte_Final_LexQuimica_Compilador_2026-3.pdf` y `docs/design_decisions.md` para la especificación formal, arquitectura detallada, decisiones de diseño, fragmentos de implementación y evidencias de ejecución.
