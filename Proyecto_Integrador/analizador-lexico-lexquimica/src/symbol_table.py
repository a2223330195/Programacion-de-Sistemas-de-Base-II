"""Tabla de Símbolos jerárquica con gestión de ámbitos (scopes) y offsets."""
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


TYPE_SIZES: Dict[str, int] = {
    "int": 4,
    "float": 8,
    "bool": 1,
    "string": 16,
    "compuesto": 32,
    "function": 0,
    "void": 0,
    "any": 8,
}


@dataclass
class Symbol:
    """Entrada individual de la Tabla de Símbolos."""
    name: str
    data_type: str                     # int, float, string, bool, compuesto, function, any
    category: str = "variable"         # variable, param, function, builtin
    scope_level: int = 0
    line: int = 0
    offset: int = 0
    params: List[Tuple[str, str]] = field(default_factory=list)
    return_type: Optional[str] = None
    initialized: bool = True

    def summary(self) -> str:
        if self.category in ("function", "builtin"):
            p_str = ", ".join(f"{name}: {ptype}" for name, ptype in self.params)
            ret = self.return_type or "any"
            tag = "BUILTIN" if self.category == "builtin" else "FUNCTION"
            return f"{self.name} [{tag}] params: ({p_str}), return: {ret}"
        return (
            f"{self.name} [{self.category.upper()}] type: {self.data_type}, "
            f"scope: {self.scope_level}, offset: {self.offset}"
        )


class Scope:
    """Representa un ámbito léxico (global, función o bloque anidado)."""
    def __init__(self, scope_id: int, label: str, level: int, parent: Optional["Scope"] = None):
        self.scope_id = scope_id
        self.label = label
        self.level = level
        self.parent = parent
        self.symbols: Dict[str, Symbol] = {}

    def declare_local(self, symbol: Symbol) -> bool:
        if symbol.name in self.symbols:
            return False
        self.symbols[symbol.name] = symbol
        return True

    def lookup_local(self, name: str) -> Optional[Symbol]:
        return self.symbols.get(name)


class SymbolTable:
    """Administrador jerárquico de ámbitos con cadena de entornos padres."""
    def __init__(self):
        self._counter = 0
        self.offset_acumulado = 0
        self.global_scope = Scope(scope_id=0, label="global", level=0, parent=None)
        self.current_scope = self.global_scope
        self.all_scopes: List[Scope] = [self.global_scope]

    def enter_scope(self, label: str) -> Scope:
        self._counter += 1
        nuevo = Scope(
            scope_id=self._counter,
            label=label,
            level=self.current_scope.level + 1,
            parent=self.current_scope,
        )
        self.current_scope = nuevo
        self.all_scopes.append(nuevo)
        return nuevo

    def exit_scope(self) -> None:
        if self.current_scope.parent is not None:
            self.current_scope = self.current_scope.parent

    def declare(
        self,
        name: str,
        data_type: str,
        category: str = "variable",
        line: int = 0,
        params: Optional[List[Tuple[str, str]]] = None,
        return_type: Optional[str] = None,
        initialized: bool = True,
    ) -> Optional[Symbol]:
        size = TYPE_SIZES.get(data_type, 8)
        sym = Symbol(
            name=name,
            data_type=data_type,
            category=category,
            scope_level=self.current_scope.level,
            line=line,
            offset=self.offset_acumulado if category in ("variable", "param") else 0,
            params=params or [],
            return_type=return_type,
            initialized=initialized,
        )
        if not self.current_scope.declare_local(sym):
            return None
        if category in ("variable", "param"):
            self.offset_acumulado += size
        return sym

    def lookup_local(self, name: str) -> Optional[Symbol]:
        return self.current_scope.lookup_local(name)

    def lookup(self, name: str) -> Optional[Symbol]:
        cursor = self.current_scope
        while cursor is not None:
            sym = cursor.lookup_local(name)
            if sym is not None:
                return sym
            cursor = cursor.parent
        return None

    def format_table(self, include_builtins: bool = False) -> str:
        lines: List[str] = []
        for scope in self.all_scopes:
            entries = [
                sym for sym in scope.symbols.values()
                if include_builtins or sym.category != "builtin"
            ]
            if not entries:
                continue
            lines.append(f"  [Ámbito {scope.scope_id}: {scope.label} | Nivel {scope.level}]")
            for sym in entries:
                lines.append(f"    - {sym.summary()}")
        return "\n".join(lines) if lines else "  (Sin símbolos definidos por el usuario)"