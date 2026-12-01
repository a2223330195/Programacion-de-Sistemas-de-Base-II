"""Sistema unificado de reporte de errores para todas las fases de LexQuimica."""
from dataclasses import dataclass
from typing import List, Optional
from antlr4.error.ErrorListener import ErrorListener


@dataclass
class CompilerError:
    """Representa un error detectado en cualquier fase del compilador."""
    phase: str    # "LEXER", "PARSER", "SEMANTIC", "RUNTIME"
    line: int
    column: int
    message: str

    def __str__(self) -> str:
        return f"[{self.phase}] Línea {self.line}, Columna {self.column}: {self.message}"


class LexQuimicaRuntimeError(Exception):
    """Excepción controlada para errores en tiempo de ejecución."""
    def __init__(self, line: int, column: int, message: str):
        super().__init__(message)
        self.line = line
        self.column = column
        self.message = message


class ErrorReporter:
    """Acumulador centralizado de errores para todo el pipeline."""
    def __init__(self):
        self.errors: List[CompilerError] = []

    def report(self, phase: str, line: int, column: int, message: str) -> None:
        self.errors.append(CompilerError(phase=phase, line=line, column=column, message=message))

    def has_errors(self, phase: Optional[str] = None) -> bool:
        if phase is None:
            return len(self.errors) > 0
        return any(e.phase == phase for e in self.errors)

    def get_errors(self, phase: Optional[str] = None) -> List[CompilerError]:
        if phase is None:
            return list(self.errors)
        return [e for e in self.errors if e.phase == phase]

    def format_all(self, phase: Optional[str] = None) -> str:
        return "\n".join(str(e) for e in self.get_errors(phase))

    def print_all(self, phase: Optional[str] = None) -> None:
        for err in self.get_errors(phase):
            print(f"  -> {err}")


class QuimicaErrorListener(ErrorListener):
    """Listener personalizado de ANTLR4 que redirige fallos al ErrorReporter."""
    def __init__(self, reporter: ErrorReporter, phase: str = "PARSER"):
        super().__init__()
        self.reporter = reporter
        self.phase = phase

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        col = column + 1
        if offendingSymbol is not None and getattr(offendingSymbol, "text", None) is not None:
            detalle = f"Cerca de '{offendingSymbol.text}': {msg}"
        else:
            detalle = msg
        self.reporter.report(self.phase, line, col, detalle)