"""Módulo de análisis léxico, análisis sintáctico (ANTLR4) y construcción del AST."""
from typing import List, Optional, Tuple
from antlr4 import CommonTokenStream, InputStream, Token

from QuimicaLexer import QuimicaLexer
from QuimicaParser import QuimicaParser
from QuimicaVisitor import QuimicaVisitor
from errors import ErrorReporter, QuimicaErrorListener
from ast_nodes import (
    ASTNode, Assign, BinOp, Block, Call, CompoundExpr, ExprStmt, FuncDecl,
    Identifier, IfStmt, Literal, Param, PrintStmt, Program, ReturnStmt,
    UnaryOp, VarDecl, WhileStmt,
)


def _unescape_string(raw: str) -> str:
    inner = raw[1:-1]
    return (
        inner.replace(r"\\", "\x00")
        .replace(r"\n", "\n")
        .replace(r"\t", "\t")
        .replace(r'\"', '"')
        .replace("\x00", "\\")
    )


class ASTBuilder(QuimicaVisitor):
    """Transforma el árbol de parseo de ANTLR4 en un AST limpio de dataclasses."""

    def __init__(self, reporter: ErrorReporter):
        super().__init__()
        self.reporter = reporter

    @staticmethod
    def _pos(ctx) -> Tuple[int, int]:
        return ctx.start.line, ctx.start.column + 1

    def visitPrograma(self, ctx: QuimicaParser.ProgramaContext) -> Program:
        decls = [self.visit(d) for d in ctx.declaracion()]
        line, col = (ctx.start.line, ctx.start.column + 1) if ctx.start else (1, 1)
        return Program(declarations=decls, line=line, column=col)

    def visitDeclaracion(self, ctx: QuimicaParser.DeclaracionContext) -> ASTNode:
        if ctx.func_decl():
            return self.visit(ctx.func_decl())
        return self.visit(ctx.sentencia())

    def visitFunc_decl(self, ctx: QuimicaParser.Func_declContext) -> FuncDecl:
        line, col = self._pos(ctx)
        name = ctx.ID().getText()
        params = self.visit(ctx.parametros()) if ctx.parametros() else []
        ret_type = ctx.tipo().getText() if ctx.tipo() else None
        body = self.visit(ctx.bloque())
        return FuncDecl(
            name=name, params=params, return_type=ret_type, body=body,
            line=line, column=col,
        )

    def visitParametros(self, ctx: QuimicaParser.ParametrosContext) -> List[Param]:
        return [self.visit(p) for p in ctx.parametro()]

    def visitParametro(self, ctx: QuimicaParser.ParametroContext) -> Param:
        line, col = self._pos(ctx)
        ptype = ctx.tipo().getText() if ctx.tipo() else None
        return Param(name=ctx.ID().getText(), param_type=ptype, line=line, column=col)

    def visitBloque(self, ctx: QuimicaParser.BloqueContext) -> Block:
        line, col = self._pos(ctx)
        stmts = [self.visit(s) for s in ctx.sentencia()]
        return Block(statements=stmts, line=line, column=col)

    def visitSentencia(self, ctx: QuimicaParser.SentenciaContext) -> ASTNode:
        return self.visit(ctx.getChild(0))

    def visitVar_decl(self, ctx: QuimicaParser.Var_declContext) -> VarDecl:
        line, col = self._pos(ctx)
        var_type = ctx.tipo().getText()
        name = ctx.ID().getText()
        init = self.visit(ctx.expr()) if ctx.expr() else None
        return VarDecl(var_type=var_type, name=name, initializer=init, line=line, column=col)

    def visitAsignacion(self, ctx: QuimicaParser.AsignacionContext) -> Assign:
        line, col = self._pos(ctx)
        return Assign(name=ctx.ID().getText(), value=self.visit(ctx.expr()), line=line, column=col)

    def visitIf_stmt(self, ctx: QuimicaParser.If_stmtContext) -> IfStmt:
        line, col = self._pos(ctx)
        cond = self.visit(ctx.expr())
        then_b = self.visit(ctx.bloque(0))
        else_b = None
        if ctx.ELSE():
            if ctx.if_stmt():
                else_b = self.visit(ctx.if_stmt())
            else:
                else_b = self.visit(ctx.bloque(1))
        return IfStmt(condition=cond, then_branch=then_b, else_branch=else_b, line=line, column=col)

    def visitWhile_stmt(self, ctx: QuimicaParser.While_stmtContext) -> WhileStmt:
        line, col = self._pos(ctx)
        return WhileStmt(
            condition=self.visit(ctx.expr()),
            body=self.visit(ctx.bloque()),
            line=line, column=col,
        )

    def visitReturn_stmt(self, ctx: QuimicaParser.Return_stmtContext) -> ReturnStmt:
        line, col = self._pos(ctx)
        val = self.visit(ctx.expr()) if ctx.expr() else None
        return ReturnStmt(value=val, line=line, column=col)

    def visitPrint_stmt(self, ctx: QuimicaParser.Print_stmtContext) -> PrintStmt:
        line, col = self._pos(ctx)
        args = self.visit(ctx.argumentos()) if ctx.argumentos() else []
        return PrintStmt(args=args, line=line, column=col)

    def visitExpr_stmt(self, ctx: QuimicaParser.Expr_stmtContext) -> ExprStmt:
        line, col = self._pos(ctx)
        return ExprStmt(expr=self.visit(ctx.expr()), line=line, column=col)

    def _visit_binary_chain(self, ctx, normalize_map=None) -> ASTNode:
        left = self.visit(ctx.children[0])
        i = 1
        while i < len(ctx.children):
            op_node = ctx.children[i]
            op_text = op_node.getText()
            if normalize_map and op_text in normalize_map:
                op_text = normalize_map[op_text]
            tok = op_node.getSymbol()
            right = self.visit(ctx.children[i + 1])
            left = BinOp(op=op_text, left=left, right=right, line=tok.line, column=tok.column + 1)
            i += 2
        return left

    def visitLogical_or(self, ctx: QuimicaParser.Logical_orContext) -> ASTNode:
        return self._visit_binary_chain(ctx, {"||": "or"})

    def visitLogical_and(self, ctx: QuimicaParser.Logical_andContext) -> ASTNode:
        return self._visit_binary_chain(ctx, {"&&": "and"})

    def visitEquality(self, ctx: QuimicaParser.EqualityContext) -> ASTNode:
        return self._visit_binary_chain(ctx)

    def visitComparison(self, ctx: QuimicaParser.ComparisonContext) -> ASTNode:
        return self._visit_binary_chain(ctx)

    def visitAddition(self, ctx: QuimicaParser.AdditionContext) -> ASTNode:
        return self._visit_binary_chain(ctx)

    def visitMultiplication(self, ctx: QuimicaParser.MultiplicationContext) -> ASTNode:
        return self._visit_binary_chain(ctx)

    def visitUnary(self, ctx: QuimicaParser.UnaryContext) -> ASTNode:
        if ctx.call():
            return self.visit(ctx.call())
        line, col = self._pos(ctx)
        op_text = ctx.children[0].getText()
        if op_text == "!":
            op_text = "not"
        return UnaryOp(op=op_text, operand=self.visit(ctx.unary()), line=line, column=col)

    def visitCall(self, ctx: QuimicaParser.CallContext) -> ASTNode:
        callee = self.visit(ctx.primary())
        if ctx.PAREN_IZQ():
            args = self.visit(ctx.argumentos()) if ctx.argumentos() else []
            if not isinstance(callee, Identifier):
                self.reporter.report(
                    "PARSER", callee.line, callee.column,
                    "Solo se puede invocar un identificador de función.",
                )
                return Call(name="<invalido>", args=args, line=callee.line, column=callee.column)
            return Call(name=callee.name, args=args, line=callee.line, column=callee.column)
        return callee

    def visitArgumentos(self, ctx: QuimicaParser.ArgumentosContext) -> List[ASTNode]:
        return [self.visit(e) for e in ctx.expr()]

    def visitPrimary(self, ctx: QuimicaParser.PrimaryContext) -> ASTNode:
        line, col = self._pos(ctx)
        if ctx.compuesto():
            return self.visit(ctx.compuesto())
        if ctx.NUMERO_FLOAT():
            return Literal(value=float(ctx.NUMERO_FLOAT().getText()), data_type="float", line=line, column=col)
        if ctx.NUMERO_INT():
            return Literal(value=int(ctx.NUMERO_INT().getText()), data_type="int", line=line, column=col)
        if ctx.STRING():
            return Literal(value=_unescape_string(ctx.STRING().getText()), data_type="string", line=line, column=col)
        if ctx.BOOL_TRUE():
            return Literal(value=True, data_type="bool", line=line, column=col)
        if ctx.BOOL_FALSE():
            return Literal(value=False, data_type="bool", line=line, column=col)
        if ctx.ID():
            return Identifier(name=ctx.ID().getText(), line=line, column=col)
        return self.visit(ctx.expr())

    def visitCompuesto(self, ctx: QuimicaParser.CompuestoContext) -> CompoundExpr:
        line, col = self._pos(ctx)
        p1_ctx = ctx.prefijo_opt(0)
        p2_ctx = ctx.prefijo_opt(1)
        pref_func = p1_ctx.prefijo().getText().lower() if p1_ctx and p1_ctx.prefijo() else None
        pref_elem = p2_ctx.prefijo().getText().lower() if p2_ctx and p2_ctx.prefijo() else None
        funcion = ctx.FUNCION().getText().lower() if ctx.FUNCION() else ""
        elemento = ctx.ELEMENTO().getText().lower() if ctx.ELEMENTO() else ""
        return CompoundExpr(
            prefijo_funcion=pref_func,
            funcion=funcion,
            prefijo_elemento=pref_elem,
            elemento=elemento,
            line=line,
            column=col,
        )


def parse_source(source: str, reporter: ErrorReporter) -> Tuple[List[Tuple[str, str, int, int]], Optional[Program]]:
    """Ejecuta Lexer + Parser ANTLR4 y construye el AST si no hay errores léxicos/sintácticos."""
    input_stream = InputStream(source)
    lexer = QuimicaLexer(input_stream)
    lexer.removeErrorListeners()
    lexer.addErrorListener(QuimicaErrorListener(reporter, phase="LEXER"))

    stream = CommonTokenStream(lexer)
    stream.fill()

    tokens: List[Tuple[str, str, int, int]] = []
    for tok in stream.tokens:
        if tok.type == Token.EOF:
            continue
        tname = lexer.symbolicNames[tok.type]
        if tname == "ERROR":
            reporter.report("LEXER", tok.line, tok.column + 1, f"Símbolo desconocido '{tok.text}'")
        elif tname == "ID_INVALIDO":
            reporter.report("LEXER", tok.line, tok.column + 1, f"Identificador inválido '{tok.text}'")
        else:
            tokens.append((tname, tok.text, tok.line, tok.column + 1))

    if reporter.has_errors("LEXER"):
        return tokens, None

    stream.seek(0)
    parser = QuimicaParser(stream)
    parser.removeErrorListeners()
    parser.addErrorListener(QuimicaErrorListener(reporter, phase="PARSER"))

    tree = parser.programa()
    if reporter.has_errors("PARSER"):
        return tokens, None

    builder = ASTBuilder(reporter)
    ast_root = builder.visit(tree)
    if reporter.has_errors():
        return tokens, None

    return tokens, ast_root


def parse_file(filepath: str, reporter: ErrorReporter) -> Tuple[List[Tuple[str, str, int, int]], Optional[Program]]:
    """Lee un archivo fuente UTF-8 y ejecuta parse_source."""
    with open(filepath, "r", encoding="utf-8") as f:
        source = f.read()
    return parse_source(source, reporter)