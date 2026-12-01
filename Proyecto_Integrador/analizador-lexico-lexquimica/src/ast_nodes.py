"""Definición de nodos del Árbol de Sintaxis Abstracta (AST) para LexQuimica."""
from dataclasses import dataclass, field
from typing import Any, List, Optional


@dataclass
class ASTNode:
    line: int = 0
    column: int = 0


@dataclass
class Program(ASTNode):
    declarations: List[ASTNode] = field(default_factory=list)


@dataclass
class Param(ASTNode):
    name: str = ""
    param_type: Optional[str] = None


@dataclass
class Block(ASTNode):
    statements: List[ASTNode] = field(default_factory=list)


@dataclass
class FuncDecl(ASTNode):
    name: str = ""
    params: List[Param] = field(default_factory=list)
    return_type: Optional[str] = None
    body: Optional[Block] = None


@dataclass
class VarDecl(ASTNode):
    var_type: str = ""
    name: str = ""
    initializer: Optional[ASTNode] = None


@dataclass
class Assign(ASTNode):
    name: str = ""
    value: Optional[ASTNode] = None


@dataclass
class IfStmt(ASTNode):
    condition: Optional[ASTNode] = None
    then_branch: Optional[Block] = None
    else_branch: Optional[ASTNode] = None  # Block o IfStmt


@dataclass
class WhileStmt(ASTNode):
    condition: Optional[ASTNode] = None
    body: Optional[Block] = None


@dataclass
class ReturnStmt(ASTNode):
    value: Optional[ASTNode] = None


@dataclass
class PrintStmt(ASTNode):
    args: List[ASTNode] = field(default_factory=list)


@dataclass
class ExprStmt(ASTNode):
    expr: Optional[ASTNode] = None


@dataclass
class BinOp(ASTNode):
    op: str = ""
    left: Optional[ASTNode] = None
    right: Optional[ASTNode] = None


@dataclass
class UnaryOp(ASTNode):
    op: str = ""
    operand: Optional[ASTNode] = None


@dataclass
class Call(ASTNode):
    name: str = ""
    args: List[ASTNode] = field(default_factory=list)


@dataclass
class Literal(ASTNode):
    value: Any = None
    data_type: str = ""  # "int", "float", "string", "bool"


@dataclass
class Identifier(ASTNode):
    name: str = ""


@dataclass
class CompoundExpr(ASTNode):
    prefijo_funcion: Optional[str] = None
    funcion: str = ""
    prefijo_elemento: Optional[str] = None
    elemento: str = ""

    def nombre_legible(self) -> str:
        p1 = f"{self.prefijo_funcion} " if self.prefijo_funcion else ""
        p2 = f"{self.prefijo_elemento} " if self.prefijo_elemento else ""
        return f"{p1}{self.funcion} de {p2}{self.elemento}"


def format_ast(node: Optional[ASTNode], indent: int = 0) -> str:
    """Devuelve una representación jerárquica legible del AST."""
    pad = "  " * indent
    if node is None:
        return f"{pad}None"
    if isinstance(node, Program):
        lines = [f"{pad}Program ({len(node.declarations)} declaraciones)"]
        for decl in node.declarations:
            lines.append(format_ast(decl, indent + 1))
        return "\n".join(lines)
    if isinstance(node, FuncDecl):
        params_str = ", ".join(
            f"{p.param_type + ' ' if p.param_type else ''}{p.name}" for p in node.params
        )
        ret_str = f" -> {node.return_type}" if node.return_type else ""
        lines = [f"{pad}FuncDecl({node.name}({params_str}){ret_str})"]
        lines.append(format_ast(node.body, indent + 1))
        return "\n".join(lines)
    if isinstance(node, Block):
        lines = [f"{pad}Block ({len(node.statements)} sentencias)"]
        for st in node.statements:
            lines.append(format_ast(st, indent + 1))
        return "\n".join(lines)
    if isinstance(node, VarDecl):
        lines = [f"{pad}VarDecl({node.var_type} {node.name})"]
        if node.initializer is not None:
            lines.append(format_ast(node.initializer, indent + 1))
        return "\n".join(lines)
    if isinstance(node, Assign):
        return f"{pad}Assign({node.name})\n{format_ast(node.value, indent + 1)}"
    if isinstance(node, IfStmt):
        lines = [f"{pad}IfStmt", f"{pad}  Cond:", format_ast(node.condition, indent + 2),
                 f"{pad}  Then:", format_ast(node.then_branch, indent + 2)]
        if node.else_branch is not None:
            lines.extend([f"{pad}  Else:", format_ast(node.else_branch, indent + 2)])
        return "\n".join(lines)
    if isinstance(node, WhileStmt):
        return "\n".join([
            f"{pad}WhileStmt",
            f"{pad}  Cond:", format_ast(node.condition, indent + 2),
            f"{pad}  Body:", format_ast(node.body, indent + 2),
        ])
    if isinstance(node, ReturnStmt):
        if node.value is None:
            return f"{pad}ReturnStmt(void)"
        return f"{pad}ReturnStmt\n{format_ast(node.value, indent + 1)}"
    if isinstance(node, PrintStmt):
        lines = [f"{pad}PrintStmt ({len(node.args)} args)"]
        for a in node.args:
            lines.append(format_ast(a, indent + 1))
        return "\n".join(lines)
    if isinstance(node, ExprStmt):
        return f"{pad}ExprStmt\n{format_ast(node.expr, indent + 1)}"
    if isinstance(node, BinOp):
        return "\n".join([
            f"{pad}BinOp('{node.op}')",
            format_ast(node.left, indent + 1),
            format_ast(node.right, indent + 1),
        ])
    if isinstance(node, UnaryOp):
        return f"{pad}UnaryOp('{node.op}')\n{format_ast(node.operand, indent + 1)}"
    if isinstance(node, Call):
        lines = [f"{pad}Call({node.name})"]
        for a in node.args:
            lines.append(format_ast(a, indent + 1))
        return "\n".join(lines)
    if isinstance(node, Literal):
        return f"{pad}Literal({node.data_type}: {node.value!r})"
    if isinstance(node, Identifier):
        return f"{pad}Identifier({node.name})"
    if isinstance(node, CompoundExpr):
        return f"{pad}CompoundExpr('{node.nombre_legible()}')"
    return f"{pad}{node!r}"