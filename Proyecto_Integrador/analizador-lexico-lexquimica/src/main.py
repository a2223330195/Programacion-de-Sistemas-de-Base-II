"""Punto de entrada principal del compilador/intérprete LexQuimica 2.0."""
import argparse
import os
import sys
from typing import List, Tuple

# Evitar RecursionError de Python antes de alcanzar Interpreter.MAX_CALL_DEPTH (500)
sys.setrecursionlimit(10000)

# Garantizar importaciones limpias al ejecutar desde la raíz o desde src/
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from ast_nodes import format_ast
from errors import ErrorReporter, LexQuimicaRuntimeError
from interpreter import Interpreter
from parser import parse_file
from semantic_analyzer import SemanticAnalyzer
from utils import format_runtime_value


def run_pipeline(
    filepath: str,
    show_tokens: bool = False,
    show_ast: bool = False,
) -> Tuple[int, str]:
    """Ejecuta las 4 fases del pipeline y devuelve (exit_code, reporte_texto)."""
    lines: List[str] = []
    reporter = ErrorReporter()

    lines.append(f"Archivo fuente: {filepath}")
    lines.append("=" * 64)

    # FASE 1 y 2: ANÁLISIS LÉXICO, SINTÁCTICO Y CONSTRUCCIÓN DEL AST
    try:
        tokens, ast_root = parse_file(filepath, reporter)
    except OSError as exc:
        lines.append(f"[ERROR] No se pudo abrir el archivo '{filepath}': {exc}")
        return 1, "\n".join(lines)

    lines.append("=== FASE 1: ANÁLISIS LÉXICO ===")
    lines.append(f"Total de tokens válidos: {len(tokens)}")
    if show_tokens:
        for idx, (tname, text, ln, col) in enumerate(tokens, 1):
            lines.append(f"  {idx:>3}: ({tname}, {text!r}) @ L{ln}:C{col}")

    if reporter.has_errors("LEXER"):
        lines.append(f"Errores léxicos detectados: {len(reporter.get_errors('LEXER'))}")
        for err in reporter.get_errors("LEXER"):
            lines.append(f"  -> {err}")
        lines.append("\nCompilación detenida en fase léxica.")
        return 1, "\n".join(lines)
    lines.append("Estado: OK (sin errores léxicos).")

    lines.append("\n=== FASE 2: ANÁLISIS SINTÁCTICO Y AST ===")
    if reporter.has_errors("PARSER") or ast_root is None:
        lines.append(f"Errores sintácticos detectados: {len(reporter.get_errors('PARSER'))}")
        for err in reporter.get_errors("PARSER"):
            lines.append(f"  -> {err}")
        lines.append("\nCompilación detenida en fase sintáctica.")
        return 1, "\n".join(lines)

    lines.append(f"AST construido con éxito. Raíz: Program ({len(ast_root.declarations)} declaraciones).")
    if show_ast:
        lines.append(format_ast(ast_root))

    # FASE 3: ANÁLISIS SEMÁNTICO Y TABLA DE SÍMBOLOS
    lines.append("\n=== FASE 3: ANÁLISIS SEMÁNTICO Y TABLA DE SÍMBOLOS ===")
    analyzer = SemanticAnalyzer(reporter)
    sym_table = analyzer.analyze(ast_root)

    if reporter.has_errors("SEMANTIC"):
        lines.append(f"Errores semánticos detectados: {len(reporter.get_errors('SEMANTIC'))}")
        for err in reporter.get_errors("SEMANTIC"):
            lines.append(f"  -> {err}")
        lines.append("\nCompilación detenida en fase semántica.")
        return 1, "\n".join(lines)

    lines.append("Tabla de Símbolos:")
    lines.append(sym_table.format_table())
    lines.append("Verificación de tipos: OK")
    lines.append("Verificación de alcances (scopes): OK")
    lines.append("Verificación semántica química: OK")

    # FASE 4: INTERPRETACIÓN Y EJECUCIÓN
    lines.append("\n=== FASE 4: INTERPRETACIÓN Y EJECUCIÓN ===")
    interpreter = Interpreter()
    try:
        output_lines = interpreter.execute(ast_root)
    except LexQuimicaRuntimeError as rerr:
        reporter.report("RUNTIME", rerr.line, rerr.column, rerr.message)
        lines.append("Error en tiempo de ejecución:")
        for err in reporter.get_errors("RUNTIME"):
            lines.append(f"  -> {err}")
        lines.append("\nCódigo de salida: 1")
        return 1, "\n".join(lines)
    except RecursionError:
        reporter.report("RUNTIME", 0, 0, "Desbordamiento de pila.")
        lines.append("Error en tiempo de ejecución:")
        for err in reporter.get_errors("RUNTIME"):
            lines.append(f"  -> {err}")
        lines.append("\nCódigo de salida: 1")
        return 1, "\n".join(lines)

    lines.append("Salida del programa:")
    if output_lines:
        for out in output_lines:
            lines.append(f"  {out}")
    else:
        lines.append("  (Sin sentencias print; estado final de memoria global:)")
        for var, val in interpreter.global_env.values.items():
            lines.append(f"  {var} = {format_runtime_value(val)}")

    lines.append("\nCódigo de salida: 0")
    return 0, "\n".join(lines)


def main(argv=None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    ap = argparse.ArgumentParser(
        description="Compilador e intérprete completo para el lenguaje LexQuimica 2.0"
    )
    ap.add_argument(
        "archivo",
        nargs="?",
        default="tests/valid/quimica.txt",
        help="Ruta del archivo fuente .txt de LexQuimica",
    )
    ap.add_argument("--tokens", action="store_true", help="Muestra el listado completo de tokens")
    ap.add_argument("--ast", action="store_true", help="Muestra la estructura completa del AST")
    ap.add_argument("-o", "--output", help="Guarda el reporte completo de salida en un archivo .txt")
    args = ap.parse_args(argv)

    exit_code, report = run_pipeline(args.archivo, show_tokens=args.tokens, show_ast=args.ast)
    print(report)

    if args.output:
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(report + "\n")

    return exit_code


if __name__ == "__main__":
    sys.exit(main())