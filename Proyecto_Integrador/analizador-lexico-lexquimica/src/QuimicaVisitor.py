# Generated from grammar/Quimica.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .QuimicaParser import QuimicaParser
else:
    from QuimicaParser import QuimicaParser

# This class defines a complete generic visitor for a parse tree produced by QuimicaParser.

class QuimicaVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by QuimicaParser#programa.
    def visitPrograma(self, ctx:QuimicaParser.ProgramaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#declaracion.
    def visitDeclaracion(self, ctx:QuimicaParser.DeclaracionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#func_decl.
    def visitFunc_decl(self, ctx:QuimicaParser.Func_declContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#parametros.
    def visitParametros(self, ctx:QuimicaParser.ParametrosContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#parametro.
    def visitParametro(self, ctx:QuimicaParser.ParametroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#tipo.
    def visitTipo(self, ctx:QuimicaParser.TipoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#bloque.
    def visitBloque(self, ctx:QuimicaParser.BloqueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#sentencia.
    def visitSentencia(self, ctx:QuimicaParser.SentenciaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#var_decl.
    def visitVar_decl(self, ctx:QuimicaParser.Var_declContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#asignacion.
    def visitAsignacion(self, ctx:QuimicaParser.AsignacionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#if_stmt.
    def visitIf_stmt(self, ctx:QuimicaParser.If_stmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#while_stmt.
    def visitWhile_stmt(self, ctx:QuimicaParser.While_stmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#return_stmt.
    def visitReturn_stmt(self, ctx:QuimicaParser.Return_stmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#print_stmt.
    def visitPrint_stmt(self, ctx:QuimicaParser.Print_stmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#expr_stmt.
    def visitExpr_stmt(self, ctx:QuimicaParser.Expr_stmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#expr.
    def visitExpr(self, ctx:QuimicaParser.ExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#logical_or.
    def visitLogical_or(self, ctx:QuimicaParser.Logical_orContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#logical_and.
    def visitLogical_and(self, ctx:QuimicaParser.Logical_andContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#equality.
    def visitEquality(self, ctx:QuimicaParser.EqualityContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#comparison.
    def visitComparison(self, ctx:QuimicaParser.ComparisonContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#addition.
    def visitAddition(self, ctx:QuimicaParser.AdditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#multiplication.
    def visitMultiplication(self, ctx:QuimicaParser.MultiplicationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#unary.
    def visitUnary(self, ctx:QuimicaParser.UnaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#call.
    def visitCall(self, ctx:QuimicaParser.CallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#argumentos.
    def visitArgumentos(self, ctx:QuimicaParser.ArgumentosContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#primary.
    def visitPrimary(self, ctx:QuimicaParser.PrimaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#compuesto.
    def visitCompuesto(self, ctx:QuimicaParser.CompuestoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#prefijo_opt.
    def visitPrefijo_opt(self, ctx:QuimicaParser.Prefijo_optContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by QuimicaParser#prefijo.
    def visitPrefijo(self, ctx:QuimicaParser.PrefijoContext):
        return self.visitChildren(ctx)



del QuimicaParser