# Generated from grammar/Quimica.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .QuimicaParser import QuimicaParser
else:
    from QuimicaParser import QuimicaParser

# This class defines a complete listener for a parse tree produced by QuimicaParser.
class QuimicaListener(ParseTreeListener):

    # Enter a parse tree produced by QuimicaParser#programa.
    def enterPrograma(self, ctx:QuimicaParser.ProgramaContext):
        pass

    # Exit a parse tree produced by QuimicaParser#programa.
    def exitPrograma(self, ctx:QuimicaParser.ProgramaContext):
        pass


    # Enter a parse tree produced by QuimicaParser#declaracion.
    def enterDeclaracion(self, ctx:QuimicaParser.DeclaracionContext):
        pass

    # Exit a parse tree produced by QuimicaParser#declaracion.
    def exitDeclaracion(self, ctx:QuimicaParser.DeclaracionContext):
        pass


    # Enter a parse tree produced by QuimicaParser#func_decl.
    def enterFunc_decl(self, ctx:QuimicaParser.Func_declContext):
        pass

    # Exit a parse tree produced by QuimicaParser#func_decl.
    def exitFunc_decl(self, ctx:QuimicaParser.Func_declContext):
        pass


    # Enter a parse tree produced by QuimicaParser#parametros.
    def enterParametros(self, ctx:QuimicaParser.ParametrosContext):
        pass

    # Exit a parse tree produced by QuimicaParser#parametros.
    def exitParametros(self, ctx:QuimicaParser.ParametrosContext):
        pass


    # Enter a parse tree produced by QuimicaParser#parametro.
    def enterParametro(self, ctx:QuimicaParser.ParametroContext):
        pass

    # Exit a parse tree produced by QuimicaParser#parametro.
    def exitParametro(self, ctx:QuimicaParser.ParametroContext):
        pass


    # Enter a parse tree produced by QuimicaParser#tipo.
    def enterTipo(self, ctx:QuimicaParser.TipoContext):
        pass

    # Exit a parse tree produced by QuimicaParser#tipo.
    def exitTipo(self, ctx:QuimicaParser.TipoContext):
        pass


    # Enter a parse tree produced by QuimicaParser#bloque.
    def enterBloque(self, ctx:QuimicaParser.BloqueContext):
        pass

    # Exit a parse tree produced by QuimicaParser#bloque.
    def exitBloque(self, ctx:QuimicaParser.BloqueContext):
        pass


    # Enter a parse tree produced by QuimicaParser#sentencia.
    def enterSentencia(self, ctx:QuimicaParser.SentenciaContext):
        pass

    # Exit a parse tree produced by QuimicaParser#sentencia.
    def exitSentencia(self, ctx:QuimicaParser.SentenciaContext):
        pass


    # Enter a parse tree produced by QuimicaParser#var_decl.
    def enterVar_decl(self, ctx:QuimicaParser.Var_declContext):
        pass

    # Exit a parse tree produced by QuimicaParser#var_decl.
    def exitVar_decl(self, ctx:QuimicaParser.Var_declContext):
        pass


    # Enter a parse tree produced by QuimicaParser#asignacion.
    def enterAsignacion(self, ctx:QuimicaParser.AsignacionContext):
        pass

    # Exit a parse tree produced by QuimicaParser#asignacion.
    def exitAsignacion(self, ctx:QuimicaParser.AsignacionContext):
        pass


    # Enter a parse tree produced by QuimicaParser#if_stmt.
    def enterIf_stmt(self, ctx:QuimicaParser.If_stmtContext):
        pass

    # Exit a parse tree produced by QuimicaParser#if_stmt.
    def exitIf_stmt(self, ctx:QuimicaParser.If_stmtContext):
        pass


    # Enter a parse tree produced by QuimicaParser#while_stmt.
    def enterWhile_stmt(self, ctx:QuimicaParser.While_stmtContext):
        pass

    # Exit a parse tree produced by QuimicaParser#while_stmt.
    def exitWhile_stmt(self, ctx:QuimicaParser.While_stmtContext):
        pass


    # Enter a parse tree produced by QuimicaParser#return_stmt.
    def enterReturn_stmt(self, ctx:QuimicaParser.Return_stmtContext):
        pass

    # Exit a parse tree produced by QuimicaParser#return_stmt.
    def exitReturn_stmt(self, ctx:QuimicaParser.Return_stmtContext):
        pass


    # Enter a parse tree produced by QuimicaParser#print_stmt.
    def enterPrint_stmt(self, ctx:QuimicaParser.Print_stmtContext):
        pass

    # Exit a parse tree produced by QuimicaParser#print_stmt.
    def exitPrint_stmt(self, ctx:QuimicaParser.Print_stmtContext):
        pass


    # Enter a parse tree produced by QuimicaParser#expr_stmt.
    def enterExpr_stmt(self, ctx:QuimicaParser.Expr_stmtContext):
        pass

    # Exit a parse tree produced by QuimicaParser#expr_stmt.
    def exitExpr_stmt(self, ctx:QuimicaParser.Expr_stmtContext):
        pass


    # Enter a parse tree produced by QuimicaParser#expr.
    def enterExpr(self, ctx:QuimicaParser.ExprContext):
        pass

    # Exit a parse tree produced by QuimicaParser#expr.
    def exitExpr(self, ctx:QuimicaParser.ExprContext):
        pass


    # Enter a parse tree produced by QuimicaParser#logical_or.
    def enterLogical_or(self, ctx:QuimicaParser.Logical_orContext):
        pass

    # Exit a parse tree produced by QuimicaParser#logical_or.
    def exitLogical_or(self, ctx:QuimicaParser.Logical_orContext):
        pass


    # Enter a parse tree produced by QuimicaParser#logical_and.
    def enterLogical_and(self, ctx:QuimicaParser.Logical_andContext):
        pass

    # Exit a parse tree produced by QuimicaParser#logical_and.
    def exitLogical_and(self, ctx:QuimicaParser.Logical_andContext):
        pass


    # Enter a parse tree produced by QuimicaParser#equality.
    def enterEquality(self, ctx:QuimicaParser.EqualityContext):
        pass

    # Exit a parse tree produced by QuimicaParser#equality.
    def exitEquality(self, ctx:QuimicaParser.EqualityContext):
        pass


    # Enter a parse tree produced by QuimicaParser#comparison.
    def enterComparison(self, ctx:QuimicaParser.ComparisonContext):
        pass

    # Exit a parse tree produced by QuimicaParser#comparison.
    def exitComparison(self, ctx:QuimicaParser.ComparisonContext):
        pass


    # Enter a parse tree produced by QuimicaParser#addition.
    def enterAddition(self, ctx:QuimicaParser.AdditionContext):
        pass

    # Exit a parse tree produced by QuimicaParser#addition.
    def exitAddition(self, ctx:QuimicaParser.AdditionContext):
        pass


    # Enter a parse tree produced by QuimicaParser#multiplication.
    def enterMultiplication(self, ctx:QuimicaParser.MultiplicationContext):
        pass

    # Exit a parse tree produced by QuimicaParser#multiplication.
    def exitMultiplication(self, ctx:QuimicaParser.MultiplicationContext):
        pass


    # Enter a parse tree produced by QuimicaParser#unary.
    def enterUnary(self, ctx:QuimicaParser.UnaryContext):
        pass

    # Exit a parse tree produced by QuimicaParser#unary.
    def exitUnary(self, ctx:QuimicaParser.UnaryContext):
        pass


    # Enter a parse tree produced by QuimicaParser#call.
    def enterCall(self, ctx:QuimicaParser.CallContext):
        pass

    # Exit a parse tree produced by QuimicaParser#call.
    def exitCall(self, ctx:QuimicaParser.CallContext):
        pass


    # Enter a parse tree produced by QuimicaParser#argumentos.
    def enterArgumentos(self, ctx:QuimicaParser.ArgumentosContext):
        pass

    # Exit a parse tree produced by QuimicaParser#argumentos.
    def exitArgumentos(self, ctx:QuimicaParser.ArgumentosContext):
        pass


    # Enter a parse tree produced by QuimicaParser#primary.
    def enterPrimary(self, ctx:QuimicaParser.PrimaryContext):
        pass

    # Exit a parse tree produced by QuimicaParser#primary.
    def exitPrimary(self, ctx:QuimicaParser.PrimaryContext):
        pass


    # Enter a parse tree produced by QuimicaParser#compuesto.
    def enterCompuesto(self, ctx:QuimicaParser.CompuestoContext):
        pass

    # Exit a parse tree produced by QuimicaParser#compuesto.
    def exitCompuesto(self, ctx:QuimicaParser.CompuestoContext):
        pass


    # Enter a parse tree produced by QuimicaParser#prefijo_opt.
    def enterPrefijo_opt(self, ctx:QuimicaParser.Prefijo_optContext):
        pass

    # Exit a parse tree produced by QuimicaParser#prefijo_opt.
    def exitPrefijo_opt(self, ctx:QuimicaParser.Prefijo_optContext):
        pass


    # Enter a parse tree produced by QuimicaParser#prefijo.
    def enterPrefijo(self, ctx:QuimicaParser.PrefijoContext):
        pass

    # Exit a parse tree produced by QuimicaParser#prefijo.
    def exitPrefijo(self, ctx:QuimicaParser.PrefijoContext):
        pass



del QuimicaParser