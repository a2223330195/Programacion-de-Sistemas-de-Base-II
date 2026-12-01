"""Intérprete directo del AST (patrón Visitor) para LexQuimica."""
from typing import Any, Dict, List, Optional

from ast_nodes import (
    ASTNode, Assign, BinOp, Block, Call, CompoundExpr, ExprStmt, FuncDecl,
    Identifier, IfStmt, Literal, PrintStmt, Program, ReturnStmt, UnaryOp,
    VarDecl, WhileStmt,
)
from errors import LexQuimicaRuntimeError
from utils import ChemicalCompound, construir_compuesto, format_runtime_value


_UNINITIALIZED = object()


class _ReturnSignal(Exception):
    """Señal interna para desenrollar la pila al ejecutar 'return'."""
    def __init__(self, value: Any):
        self.value = value


class RuntimeEnv:
    """Entorno dinámico de variables con enlace al ámbito padre."""
    def __init__(self, parent: Optional["RuntimeEnv"] = None):
        self.parent = parent
        self.values: Dict[str, Any] = {}

    def define(self, name: str, value: Any) -> None:
        self.values[name] = value

    def assign(self, name: str, value: Any) -> None:
        env = self._locate(name)
        if env is not None:
            env.values[name] = value
        else:
            self.values[name] = value

    def get(self, name: str, line: int, col: int) -> Any:
        env = self._locate(name)
        if env is None:
            raise LexQuimicaRuntimeError(line, col, f"Variable '{name}' no definida en ejecución.")
        val = env.values[name]
        if val is _UNINITIALIZED:
            raise LexQuimicaRuntimeError(line, col, f"Variable '{name}' utilizada sin inicializar.")
        return val

    def _locate(self, name: str) -> Optional["RuntimeEnv"]:
        cursor: Optional[RuntimeEnv] = self
        while cursor is not None:
            if name in cursor.values:
                return cursor
            cursor = cursor.parent
        return None


class Interpreter:
    """Ejecuta el AST validado de LexQuimica."""
    MAX_CALL_DEPTH = 500
    MAX_LOOP_ITERS = 100_000

    def __init__(self):
        self.global_env = RuntimeEnv()
        self.functions: Dict[str, FuncDecl] = {}
        self.output: List[str] = []
        self._call_depth = 0

    def execute(self, program: Program) -> List[str]:
        # Registrar definiciones de funciones
        for decl in program.declarations:
            if isinstance(decl, FuncDecl):
                self.functions[decl.name] = decl

        # Ejecutar sentencias de nivel global
        for decl in program.declarations:
            if not isinstance(decl, FuncDecl):
                self._eval(decl, self.global_env)

        return self.output

    def _eval(self, node: Optional[ASTNode], env: RuntimeEnv) -> Any:
        if node is None:
            return None
        method = getattr(self, f"visit_{type(node).__name__}", None)
        if method is None:
            raise LexQuimicaRuntimeError(
                node.line, node.column, f"Nodo AST no soportado: {type(node).__name__}"
            )
        try:
            return method(node, env)
        except (LexQuimicaRuntimeError, _ReturnSignal):
            raise
        except (TypeError, ValueError, AttributeError) as exc:
            raise LexQuimicaRuntimeError(
                node.line, node.column, f"Error de ejecución: {exc}"
            )

    def visit_Block(self, node: Block, env: RuntimeEnv) -> Any:
        local_env = RuntimeEnv(parent=env)
        for stmt in node.statements:
            self._eval(stmt, local_env)
        return None

    def visit_VarDecl(self, node: VarDecl, env: RuntimeEnv) -> Any:
        val = self._eval(node.initializer, env) if node.initializer is not None else _UNINITIALIZED
        if node.var_type == "float" and isinstance(val, int) and not isinstance(val, bool):
            val = float(val)
        env.define(node.name, val)
        return val

    def visit_Assign(self, node: Assign, env: RuntimeEnv) -> Any:
        val = self._eval(node.value, env)
        env.assign(node.name, val)
        return val

    def visit_IfStmt(self, node: IfStmt, env: RuntimeEnv) -> Any:
        cond = self._eval(node.condition, env)
        if cond:
            self._eval(node.then_branch, env)
        elif node.else_branch is not None:
            self._eval(node.else_branch, env)
        return None

    def visit_WhileStmt(self, node: WhileStmt, env: RuntimeEnv) -> Any:
        iters = 0
        while self._eval(node.condition, env):
            iters += 1
            if iters > self.MAX_LOOP_ITERS:
                raise LexQuimicaRuntimeError(
                    node.line, node.column, "Límite de iteraciones excedido (posible bucle infinito)."
                )
            self._eval(node.body, env)
        return None

    def visit_ReturnStmt(self, node: ReturnStmt, env: RuntimeEnv) -> Any:
        val = self._eval(node.value, env) if node.value is not None else None
        raise _ReturnSignal(val)

    def visit_PrintStmt(self, node: PrintStmt, env: RuntimeEnv) -> Any:
        rendered = [format_runtime_value(self._eval(arg, env)) for arg in node.args]
        line_text = " ".join(rendered)
        self.output.append(line_text)
        return None

    def visit_ExprStmt(self, node: ExprStmt, env: RuntimeEnv) -> Any:
        return self._eval(node.expr, env)

    def visit_BinOp(self, node: BinOp, env: RuntimeEnv) -> Any:
        op = node.op
        # Cortocircuito lógico
        if op == "and":
            left = self._eval(node.left, env)
            return bool(left) and bool(self._eval(node.right, env))
        if op == "or":
            left = self._eval(node.left, env)
            return bool(left) or bool(self._eval(node.right, env))

        left = self._eval(node.left, env)
        right = self._eval(node.right, env)

        if op == "+":
            return left + right
        if op == "-":
            return left - right
        if op == "*":
            return left * right
        if op == "/":
            if right == 0:
                raise LexQuimicaRuntimeError(node.line, node.column, "División por cero en tiempo de ejecución.")
            return left / right
        if op == "==":
            return left == right
        if op == "!=":
            return left != right
        if op == "<":
            return left < right
        if op == "<=":
            return left <= right
        if op == ">":
            return left > right
        if op == ">=":
            return left >= right
        raise LexQuimicaRuntimeError(node.line, node.column, f"Operador desconocido '{op}'.")

    def visit_UnaryOp(self, node: UnaryOp, env: RuntimeEnv) -> Any:
        val = self._eval(node.operand, env)
        if node.op == "not":
            return not bool(val)
        if node.op == "-":
            return -val
        raise LexQuimicaRuntimeError(node.line, node.column, f"Operador unario desconocido '{node.op}'.")

    def visit_Call(self, node: Call, env: RuntimeEnv) -> Any:
        arg_vals = [self._eval(arg, env) for arg in node.args]

        # Funciones integradas de dominio químico y conversión
        if node.name == "formula":
            comp: ChemicalCompound = arg_vals[0]
            return comp.formula
        if node.name == "masa_molar":
            comp = arg_vals[0]
            return comp.masa_molar
        if node.name == "es_metal":
            comp = arg_vals[0]
            return comp.es_metal
        if node.name == "elemento_de":
            comp = arg_vals[0]
            return comp.elemento
        if node.name == "funcion_de":
            comp = arg_vals[0]
            return comp.funcion
        if node.name == "a_float":
            return float(arg_vals[0])
        if node.name == "a_int":
            return int(arg_vals[0])

        # Funciones definidas por el usuario
        func = self.functions.get(node.name)
        if func is None:
            raise LexQuimicaRuntimeError(node.line, node.column, f"Función '{node.name}' no encontrada.")

        self._call_depth += 1
        if self._call_depth > self.MAX_CALL_DEPTH:
            raise LexQuimicaRuntimeError(
                node.line, node.column, f"Desbordamiento de pila en recursión de '{node.name}'."
            )

        func_env = RuntimeEnv(parent=self.global_env)
        for param, val in zip(func.params, arg_vals):
            if param.param_type == "float" and isinstance(val, int) and not isinstance(val, bool):
                val = float(val)
            func_env.define(param.name, val)

        try:
            if func.body:
                for stmt in func.body.statements:
                    self._eval(stmt, func_env)
            if func.return_type is not None:
                raise LexQuimicaRuntimeError(
                    node.line,
                    node.column,
                    f"La función '{node.name}' terminó sin ejecutar 'return' (esperaba '{func.return_type}').",
                )
            return None
        except _ReturnSignal as ret:
            if func.return_type == "float" and isinstance(ret.value, int) and not isinstance(ret.value, bool):
                return float(ret.value)
            return ret.value
        finally:
            self._call_depth -= 1

    def visit_Literal(self, node: Literal, env: RuntimeEnv) -> Any:
        return node.value

    def visit_Identifier(self, node: Identifier, env: RuntimeEnv) -> Any:
        return env.get(node.name, node.line, node.column)

    def visit_CompoundExpr(self, node: CompoundExpr, env: RuntimeEnv) -> ChemicalCompound:
        return construir_compuesto(
            node.prefijo_funcion, node.funcion, node.prefijo_elemento, node.elemento
        )