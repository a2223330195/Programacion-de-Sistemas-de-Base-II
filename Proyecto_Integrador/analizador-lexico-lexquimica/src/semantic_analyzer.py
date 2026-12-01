"""Analizador Semántico para LexQuimica: ámbitos, tipos, funciones y reglas químicas."""
from typing import Dict, List, Optional, Tuple

from ast_nodes import (
    ASTNode, Assign, BinOp, Block, Call, CompoundExpr, ExprStmt, FuncDecl,
    Identifier, IfStmt, Literal, PrintStmt, Program, ReturnStmt, UnaryOp,
    VarDecl, WhileStmt,
)
from errors import ErrorReporter
from symbol_table import Symbol, SymbolTable
from utils import validar_compuesto_quimico


NUMERIC_TYPES = {"int", "float"}


def is_assignable(target_type: str, source_type: str) -> bool:
    """Verifica si un valor de source_type puede asignarse a target_type."""
    if target_type == "any" or source_type == "any":
        return True
    if target_type == source_type:
        return True
    if target_type == "float" and source_type == "int":
        return True  # Promoción implícita int -> float
    return False


class SemanticAnalyzer:
    """Recorre el AST validando tabla de símbolos, tipos, funciones y química."""

    BUILTINS: Dict[str, Tuple[List[Tuple[str, str]], str]] = {
        "formula": ([("c", "compuesto")], "string"),
        "masa_molar": ([("c", "compuesto")], "float"),
        "es_metal": ([("c", "compuesto")], "bool"),
        "elemento_de": ([("c", "compuesto")], "string"),
        "funcion_de": ([("c", "compuesto")], "string"),
        "a_float": ([("x", "int")], "float"),
        "a_int": ([("x", "float")], "int"),
    }

    def __init__(self, reporter: ErrorReporter):
        self.reporter = reporter
        self.symbol_table = SymbolTable()
        self.current_function: Optional[Symbol] = None
        self._register_builtins()

    def _register_builtins(self) -> None:
        for name, (params, ret_type) in self.BUILTINS.items():
            self.symbol_table.declare(
                name=name,
                data_type="function",
                category="builtin",
                line=0,
                params=params,
                return_type=ret_type,
            )

    def analyze(self, program: Program) -> SymbolTable:
        # Pasada 1: registrar todas las firmas de funciones en el ámbito global (soporta recursión)
        for decl in program.declarations:
            if isinstance(decl, FuncDecl):
                param_sig = [(p.name, p.param_type or "any") for p in decl.params]
                ret_type = decl.return_type or "any"
                sym = self.symbol_table.declare(
                    name=decl.name,
                    data_type="function",
                    category="function",
                    line=decl.line,
                    params=param_sig,
                    return_type=ret_type,
                )
                if sym is None:
                    self.reporter.report(
                        "SEMANTIC", decl.line, decl.column,
                        f"Redeclaración de la función '{decl.name}' en el ámbito global.",
                    )

        # Pasada 2: analizar cuerpos de funciones y sentencias globales
        for decl in program.declarations:
            self.visit(decl)

        return self.symbol_table

    def visit(self, node: Optional[ASTNode]) -> str:
        if node is None:
            return "void"
        method_name = f"visit_{type(node).__name__}"
        visitor = getattr(self, method_name, self.generic_visit)
        return visitor(node)

    def generic_visit(self, node: ASTNode) -> str:
        return "any"

    def visit_FuncDecl(self, node: FuncDecl) -> str:
        func_sym = self.symbol_table.lookup_local(node.name)
        prev_func = self.current_function
        self.current_function = func_sym

        self.symbol_table.enter_scope(f"func {node.name}")
        for param in node.params:
            ptype = param.param_type or "any"
            inserted = self.symbol_table.declare(
                name=param.name,
                data_type=ptype,
                category="param",
                line=param.line,
                initialized=True,
            )
            if inserted is None:
                self.reporter.report(
                    "SEMANTIC", param.line, param.column,
                    f"Parámetro duplicado '{param.name}' en la función '{node.name}'.",
                )

        if node.body:
            for stmt in node.body.statements:
                self.visit(stmt)

        self.symbol_table.exit_scope()
        self.current_function = prev_func
        return "void"

    def visit_Block(self, node: Block) -> str:
        self.symbol_table.enter_scope(f"bloque@L{node.line}")
        for stmt in node.statements:
            self.visit(stmt)
        self.symbol_table.exit_scope()
        return "void"

    def visit_VarDecl(self, node: VarDecl) -> str:
        init_type = None
        if node.initializer is not None:
            init_type = self.visit(node.initializer)
            if not is_assignable(node.var_type, init_type):
                self.reporter.report(
                    "SEMANTIC", node.line, node.column,
                    f"Error de tipo: no se puede inicializar la variable '{node.name}' "
                    f"({node.var_type}) con una expresión de tipo '{init_type}'.",
                )

        sym = self.symbol_table.declare(
            name=node.name,
            data_type=node.var_type,
            category="variable",
            line=node.line,
            initialized=(node.initializer is not None),
        )
        if sym is None:
            self.reporter.report(
                "SEMANTIC", node.line, node.column,
                f"Redeclaración de la variable '{node.name}' en el mismo ámbito.",
            )
        return node.var_type

    def visit_Assign(self, node: Assign) -> str:
        expr_type = self.visit(node.value)
        existing = self.symbol_table.lookup(node.name)

        if existing is not None:
            if existing.category in ("function", "builtin"):
                self.reporter.report(
                    "SEMANTIC", node.line, node.column,
                    f"No se puede asignar un valor a la función '{node.name}'.",
                )
                return "any"
            if not is_assignable(existing.data_type, expr_type):
                self.reporter.report(
                    "SEMANTIC", node.line, node.column,
                    f"Error de tipo: no se puede asignar '{expr_type}' a la variable "
                    f"'{node.name}' de tipo '{existing.data_type}'.",
                )
            existing.initialized = True
            return existing.data_type

        # Declaración implícita por primera asignación (compatibilidad con LexQuimica Base 1)
        inferred = expr_type if expr_type != "void" else "any"
        self.symbol_table.declare(
            name=node.name,
            data_type=inferred,
            category="variable",
            line=node.line,
            initialized=True,
        )
        return inferred

    def visit_IfStmt(self, node: IfStmt) -> str:
        cond_type = self.visit(node.condition)
        if cond_type not in ("bool", "any"):
            self.reporter.report(
                "SEMANTIC", node.line, node.column,
                f"La condición de 'if' debe ser de tipo 'bool', se recibió '{cond_type}'.",
            )
        self.visit(node.then_branch)
        if node.else_branch is not None:
            self.visit(node.else_branch)
        return "void"

    def visit_WhileStmt(self, node: WhileStmt) -> str:
        cond_type = self.visit(node.condition)
        if cond_type not in ("bool", "any"):
            self.reporter.report(
                "SEMANTIC", node.line, node.column,
                f"La condición de 'while' debe ser de tipo 'bool', se recibió '{cond_type}'.",
            )
        self.visit(node.body)
        return "void"

    def visit_ReturnStmt(self, node: ReturnStmt) -> str:
        if self.current_function is None:
            self.reporter.report(
                "SEMANTIC", node.line, node.column,
                "La sentencia 'return' solo es válida dentro de una función.",
            )
            return "void"

        ret_type = self.visit(node.value) if node.value is not None else "void"
        expected = self.current_function.return_type or "any"
        if expected != "any":
            if expected == "void" and ret_type != "void":
                self.reporter.report(
                    "SEMANTIC", node.line, node.column,
                    f"La función '{self.current_function.name}' no debe retornar un valor.",
                )
            elif expected != "void" and not is_assignable(expected, ret_type):
                self.reporter.report(
                    "SEMANTIC", node.line, node.column,
                    f"Error de tipo en 'return': la función '{self.current_function.name}' "
                    f"espera '{expected}', pero se retornó '{ret_type}'.",
                )
        return ret_type

    def visit_PrintStmt(self, node: PrintStmt) -> str:
        for arg in node.args:
            self.visit(arg)
        return "void"

    def visit_ExprStmt(self, node: ExprStmt) -> str:
        return self.visit(node.expr)

    def visit_BinOp(self, node: BinOp) -> str:
        lt = self.visit(node.left)
        rt = self.visit(node.right)
        op = node.op

        if op in ("and", "or"):
            if lt not in ("bool", "any") or rt not in ("bool", "any"):
                self.reporter.report(
                    "SEMANTIC", node.line, node.column,
                    f"Error de tipo: operador lógico '{op}' requiere 'bool', se obtuvo '{lt}' y '{rt}'.",
                )
            return "bool"

        if op in ("==", "!="):
            if lt != "any" and rt != "any" and lt != rt and not ({lt, rt} <= NUMERIC_TYPES):
                self.reporter.report(
                    "SEMANTIC", node.line, node.column,
                    f"Error de tipo: no se puede comparar '{lt}' con '{rt}' mediante '{op}'.",
                )
            return "bool"

        if op in ("<", "<=", ">", ">="):
            if (lt != "any" and lt not in NUMERIC_TYPES) or (rt != "any" and rt not in NUMERIC_TYPES):
                self.reporter.report(
                    "SEMANTIC", node.line, node.column,
                    f"Error de tipo: operador relacional '{op}' solo admite operandos numéricos "
                    f"(se recibió '{lt}' y '{rt}').",
                )
            return "bool"

        if op == "+":
            if lt == "string" and rt == "string":
                return "string"
            if (lt in NUMERIC_TYPES or lt == "any") and (rt in NUMERIC_TYPES or rt == "any"):
                if "float" in (lt, rt):
                    return "float"
                if "int" in (lt, rt):
                    return "int"
                return "any"
            self.reporter.report(
                "SEMANTIC", node.line, node.column,
                f"Error de tipo: operación '+' no permitida entre '{lt}' y '{rt}'.",
            )
            return "any"

        if op in ("-", "*", "/"):
            if (lt in NUMERIC_TYPES or lt == "any") and (rt in NUMERIC_TYPES or rt == "any"):
                if op == "/" or "float" in (lt, rt):
                    return "float"
                if "int" in (lt, rt):
                    return "int"
                return "any"
            self.reporter.report(
                "SEMANTIC", node.line, node.column,
                f"Error de tipo: operación '{op}' no permitida entre '{lt}' y '{rt}'.",
            )
            return "any"

        return "any"

    def visit_UnaryOp(self, node: UnaryOp) -> str:
        ot = self.visit(node.operand)
        if node.op == "not":
            if ot not in ("bool", "any"):
                self.reporter.report(
                    "SEMANTIC", node.line, node.column,
                    f"Error de tipo: operador 'not' requiere 'bool', se recibió '{ot}'.",
                )
            return "bool"
        if node.op == "-":
            if ot not in NUMERIC_TYPES and ot != "any":
                self.reporter.report(
                    "SEMANTIC", node.line, node.column,
                    f"Error de tipo: operador unario '-' requiere tipo numérico, se recibió '{ot}'.",
                )
            return ot
        return "any"

    def visit_Call(self, node: Call) -> str:
        arg_types = [self.visit(arg) for arg in node.args]
        sym = self.symbol_table.lookup(node.name)

        if sym is None:
            self.reporter.report(
                "SEMANTIC", node.line, node.column,
                f"Función '{node.name}' no declarada.",
            )
            return "any"

        if sym.category not in ("function", "builtin"):
            self.reporter.report(
                "SEMANTIC", node.line, node.column,
                f"El identificador '{node.name}' es de tipo '{sym.data_type}' y no es una función invocable.",
            )
            return "any"

        expected_params = sym.params
        if len(arg_types) != len(expected_params):
            self.reporter.report(
                "SEMANTIC", node.line, node.column,
                f"La función '{node.name}' espera {len(expected_params)} argumento(s), "
                f"pero se recibieron {len(arg_types)}.",
            )
        else:
            for idx, ((pname, ptype), atype) in enumerate(zip(expected_params, arg_types), 1):
                if not is_assignable(ptype, atype):
                    self.reporter.report(
                        "SEMANTIC", node.line, node.column,
                        f"Error de tipo en argumento {idx} ('{pname}') de '{node.name}': "
                        f"esperado '{ptype}', recibido '{atype}'.",
                    )

        return sym.return_type or "any"

    def visit_Literal(self, node: Literal) -> str:
        return node.data_type

    def visit_Identifier(self, node: Identifier) -> str:
        sym = self.symbol_table.lookup(node.name)
        if sym is None:
            self.reporter.report(
                "SEMANTIC", node.line, node.column,
                f"Variable '{node.name}' no declarada en el ámbito actual.",
            )
            return "any"
        if sym.category in ("function", "builtin"):
            return "function"
        return sym.data_type

    def visit_CompoundExpr(self, node: CompoundExpr) -> str:
        errores_quimicos = validar_compuesto_quimico(
            node.prefijo_funcion, node.funcion, node.prefijo_elemento, node.elemento
        )
        for err in errores_quimicos:
            self.reporter.report("SEMANTIC", node.line, node.column, f"Error Químico: {err}")
        return "compuesto"