# Generated from grammar/Quimica.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,52,258,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        2,27,7,27,2,28,7,28,1,0,5,0,60,8,0,10,0,12,0,63,9,0,1,0,1,0,1,1,
        1,1,3,1,69,8,1,1,2,1,2,1,2,1,2,3,2,75,8,2,1,2,1,2,1,2,3,2,80,8,2,
        1,2,1,2,1,3,1,3,1,3,5,3,87,8,3,10,3,12,3,90,9,3,1,4,3,4,93,8,4,1,
        4,1,4,1,5,1,5,1,6,1,6,5,6,101,8,6,10,6,12,6,104,9,6,1,6,1,6,1,7,
        1,7,1,7,1,7,1,7,1,7,1,7,1,7,3,7,116,8,7,1,8,1,8,1,8,1,8,3,8,122,
        8,8,1,8,1,8,1,9,1,9,1,9,1,9,1,9,1,10,1,10,1,10,1,10,1,10,1,10,3,
        10,137,8,10,3,10,139,8,10,1,11,1,11,1,11,1,11,1,12,1,12,3,12,147,
        8,12,1,12,1,12,1,13,1,13,1,13,3,13,154,8,13,1,13,1,13,1,13,1,14,
        1,14,1,14,1,15,1,15,1,16,1,16,1,16,5,16,167,8,16,10,16,12,16,170,
        9,16,1,17,1,17,1,17,5,17,175,8,17,10,17,12,17,178,9,17,1,18,1,18,
        1,18,5,18,183,8,18,10,18,12,18,186,9,18,1,19,1,19,1,19,5,19,191,
        8,19,10,19,12,19,194,9,19,1,20,1,20,1,20,5,20,199,8,20,10,20,12,
        20,202,9,20,1,21,1,21,1,21,5,21,207,8,21,10,21,12,21,210,9,21,1,
        22,1,22,1,22,3,22,215,8,22,1,23,1,23,1,23,3,23,220,8,23,1,23,3,23,
        223,8,23,1,24,1,24,1,24,5,24,228,8,24,10,24,12,24,231,9,24,1,25,
        1,25,1,25,1,25,1,25,1,25,1,25,1,25,1,25,1,25,1,25,3,25,244,8,25,
        1,26,1,26,1,26,1,26,1,26,1,26,1,27,1,27,3,27,254,8,27,1,28,1,28,
        1,28,0,0,29,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,
        38,40,42,44,46,48,50,52,54,56,0,7,1,0,7,11,1,0,27,28,1,0,29,32,1,
        0,34,35,1,0,36,37,2,0,16,16,35,35,1,0,19,25,265,0,61,1,0,0,0,2,68,
        1,0,0,0,4,70,1,0,0,0,6,83,1,0,0,0,8,92,1,0,0,0,10,96,1,0,0,0,12,
        98,1,0,0,0,14,115,1,0,0,0,16,117,1,0,0,0,18,125,1,0,0,0,20,130,1,
        0,0,0,22,140,1,0,0,0,24,144,1,0,0,0,26,150,1,0,0,0,28,158,1,0,0,
        0,30,161,1,0,0,0,32,163,1,0,0,0,34,171,1,0,0,0,36,179,1,0,0,0,38,
        187,1,0,0,0,40,195,1,0,0,0,42,203,1,0,0,0,44,214,1,0,0,0,46,216,
        1,0,0,0,48,224,1,0,0,0,50,243,1,0,0,0,52,245,1,0,0,0,54,253,1,0,
        0,0,56,255,1,0,0,0,58,60,3,2,1,0,59,58,1,0,0,0,60,63,1,0,0,0,61,
        59,1,0,0,0,61,62,1,0,0,0,62,64,1,0,0,0,63,61,1,0,0,0,64,65,5,0,0,
        1,65,1,1,0,0,0,66,69,3,4,2,0,67,69,3,14,7,0,68,66,1,0,0,0,68,67,
        1,0,0,0,69,3,1,0,0,0,70,71,5,1,0,0,71,72,5,49,0,0,72,74,5,41,0,0,
        73,75,3,6,3,0,74,73,1,0,0,0,74,75,1,0,0,0,75,76,1,0,0,0,76,79,5,
        42,0,0,77,78,5,38,0,0,78,80,3,10,5,0,79,77,1,0,0,0,79,80,1,0,0,0,
        80,81,1,0,0,0,81,82,3,12,6,0,82,5,1,0,0,0,83,88,3,8,4,0,84,85,5,
        40,0,0,85,87,3,8,4,0,86,84,1,0,0,0,87,90,1,0,0,0,88,86,1,0,0,0,88,
        89,1,0,0,0,89,7,1,0,0,0,90,88,1,0,0,0,91,93,3,10,5,0,92,91,1,0,0,
        0,92,93,1,0,0,0,93,94,1,0,0,0,94,95,5,49,0,0,95,9,1,0,0,0,96,97,
        7,0,0,0,97,11,1,0,0,0,98,102,5,43,0,0,99,101,3,14,7,0,100,99,1,0,
        0,0,101,104,1,0,0,0,102,100,1,0,0,0,102,103,1,0,0,0,103,105,1,0,
        0,0,104,102,1,0,0,0,105,106,5,44,0,0,106,13,1,0,0,0,107,116,3,16,
        8,0,108,116,3,18,9,0,109,116,3,20,10,0,110,116,3,22,11,0,111,116,
        3,24,12,0,112,116,3,26,13,0,113,116,3,28,14,0,114,116,3,12,6,0,115,
        107,1,0,0,0,115,108,1,0,0,0,115,109,1,0,0,0,115,110,1,0,0,0,115,
        111,1,0,0,0,115,112,1,0,0,0,115,113,1,0,0,0,115,114,1,0,0,0,116,
        15,1,0,0,0,117,118,3,10,5,0,118,121,5,49,0,0,119,120,5,33,0,0,120,
        122,3,30,15,0,121,119,1,0,0,0,121,122,1,0,0,0,122,123,1,0,0,0,123,
        124,5,39,0,0,124,17,1,0,0,0,125,126,5,49,0,0,126,127,5,33,0,0,127,
        128,3,30,15,0,128,129,5,39,0,0,129,19,1,0,0,0,130,131,5,2,0,0,131,
        132,3,30,15,0,132,138,3,12,6,0,133,136,5,3,0,0,134,137,3,20,10,0,
        135,137,3,12,6,0,136,134,1,0,0,0,136,135,1,0,0,0,137,139,1,0,0,0,
        138,133,1,0,0,0,138,139,1,0,0,0,139,21,1,0,0,0,140,141,5,4,0,0,141,
        142,3,30,15,0,142,143,3,12,6,0,143,23,1,0,0,0,144,146,5,5,0,0,145,
        147,3,30,15,0,146,145,1,0,0,0,146,147,1,0,0,0,147,148,1,0,0,0,148,
        149,5,39,0,0,149,25,1,0,0,0,150,151,5,6,0,0,151,153,5,41,0,0,152,
        154,3,48,24,0,153,152,1,0,0,0,153,154,1,0,0,0,154,155,1,0,0,0,155,
        156,5,42,0,0,156,157,5,39,0,0,157,27,1,0,0,0,158,159,3,30,15,0,159,
        160,5,39,0,0,160,29,1,0,0,0,161,162,3,32,16,0,162,31,1,0,0,0,163,
        168,3,34,17,0,164,165,5,15,0,0,165,167,3,34,17,0,166,164,1,0,0,0,
        167,170,1,0,0,0,168,166,1,0,0,0,168,169,1,0,0,0,169,33,1,0,0,0,170,
        168,1,0,0,0,171,176,3,36,18,0,172,173,5,14,0,0,173,175,3,36,18,0,
        174,172,1,0,0,0,175,178,1,0,0,0,176,174,1,0,0,0,176,177,1,0,0,0,
        177,35,1,0,0,0,178,176,1,0,0,0,179,184,3,38,19,0,180,181,7,1,0,0,
        181,183,3,38,19,0,182,180,1,0,0,0,183,186,1,0,0,0,184,182,1,0,0,
        0,184,185,1,0,0,0,185,37,1,0,0,0,186,184,1,0,0,0,187,192,3,40,20,
        0,188,189,7,2,0,0,189,191,3,40,20,0,190,188,1,0,0,0,191,194,1,0,
        0,0,192,190,1,0,0,0,192,193,1,0,0,0,193,39,1,0,0,0,194,192,1,0,0,
        0,195,200,3,42,21,0,196,197,7,3,0,0,197,199,3,42,21,0,198,196,1,
        0,0,0,199,202,1,0,0,0,200,198,1,0,0,0,200,201,1,0,0,0,201,41,1,0,
        0,0,202,200,1,0,0,0,203,208,3,44,22,0,204,205,7,4,0,0,205,207,3,
        44,22,0,206,204,1,0,0,0,207,210,1,0,0,0,208,206,1,0,0,0,208,209,
        1,0,0,0,209,43,1,0,0,0,210,208,1,0,0,0,211,212,7,5,0,0,212,215,3,
        44,22,0,213,215,3,46,23,0,214,211,1,0,0,0,214,213,1,0,0,0,215,45,
        1,0,0,0,216,222,3,50,25,0,217,219,5,41,0,0,218,220,3,48,24,0,219,
        218,1,0,0,0,219,220,1,0,0,0,220,221,1,0,0,0,221,223,5,42,0,0,222,
        217,1,0,0,0,222,223,1,0,0,0,223,47,1,0,0,0,224,229,3,30,15,0,225,
        226,5,40,0,0,226,228,3,30,15,0,227,225,1,0,0,0,228,231,1,0,0,0,229,
        227,1,0,0,0,229,230,1,0,0,0,230,49,1,0,0,0,231,229,1,0,0,0,232,244,
        3,52,26,0,233,244,5,46,0,0,234,244,5,48,0,0,235,244,5,45,0,0,236,
        244,5,12,0,0,237,244,5,13,0,0,238,244,5,49,0,0,239,240,5,41,0,0,
        240,241,3,30,15,0,241,242,5,42,0,0,242,244,1,0,0,0,243,232,1,0,0,
        0,243,233,1,0,0,0,243,234,1,0,0,0,243,235,1,0,0,0,243,236,1,0,0,
        0,243,237,1,0,0,0,243,238,1,0,0,0,243,239,1,0,0,0,244,51,1,0,0,0,
        245,246,3,54,27,0,246,247,5,17,0,0,247,248,5,18,0,0,248,249,3,54,
        27,0,249,250,5,26,0,0,250,53,1,0,0,0,251,254,3,56,28,0,252,254,1,
        0,0,0,253,251,1,0,0,0,253,252,1,0,0,0,254,55,1,0,0,0,255,256,7,6,
        0,0,256,57,1,0,0,0,25,61,68,74,79,88,92,102,115,121,136,138,146,
        153,168,176,184,192,200,208,214,219,222,229,243,253
    ]

class QuimicaParser ( Parser ):

    grammarFileName = "Quimica.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'func'", "'if'", "'else'", "'while'", 
                     "'return'", "'print'", "'int'", "'float'", "'string'", 
                     "'bool'", "'compuesto'", "'true'", "'false'", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "'de'", "'mono'", 
                     "'di'", "'tri'", "'tetra'", "'penta'", "'hexa'", "'hepta'", 
                     "<INVALID>", "'=='", "'!='", "'>='", "'<='", "'>'", 
                     "'<'", "'='", "'+'", "'-'", "'*'", "'/'", "':'", "';'", 
                     "','", "'('", "')'", "'{'", "'}'" ]

    symbolicNames = [ "<INVALID>", "FUNC", "IF", "ELSE", "WHILE", "RETURN", 
                      "PRINT", "TYPE_INT", "TYPE_FLOAT", "TYPE_STRING", 
                      "TYPE_BOOL", "TYPE_COMPUESTO", "BOOL_TRUE", "BOOL_FALSE", 
                      "AND", "OR", "NOT", "FUNCION", "CONECTOR", "MONO", 
                      "DI", "TRI", "TETRA", "PENTA", "HEXA", "HEPTA", "ELEMENTO", 
                      "IGUAL_IGUAL", "DIFERENTE", "MAYOR_IGUAL", "MENOR_IGUAL", 
                      "MAYOR", "MENOR", "ASIGNACION", "MAS", "MENOS", "MULT", 
                      "DIV", "DOS_PUNTOS", "PUNTO_COMA", "COMA", "PAREN_IZQ", 
                      "PAREN_DER", "LLAVE_IZQ", "LLAVE_DER", "STRING", "NUMERO_FLOAT", 
                      "ID_INVALIDO", "NUMERO_INT", "ID", "COMMENT", "WS", 
                      "ERROR" ]

    RULE_programa = 0
    RULE_declaracion = 1
    RULE_func_decl = 2
    RULE_parametros = 3
    RULE_parametro = 4
    RULE_tipo = 5
    RULE_bloque = 6
    RULE_sentencia = 7
    RULE_var_decl = 8
    RULE_asignacion = 9
    RULE_if_stmt = 10
    RULE_while_stmt = 11
    RULE_return_stmt = 12
    RULE_print_stmt = 13
    RULE_expr_stmt = 14
    RULE_expr = 15
    RULE_logical_or = 16
    RULE_logical_and = 17
    RULE_equality = 18
    RULE_comparison = 19
    RULE_addition = 20
    RULE_multiplication = 21
    RULE_unary = 22
    RULE_call = 23
    RULE_argumentos = 24
    RULE_primary = 25
    RULE_compuesto = 26
    RULE_prefijo_opt = 27
    RULE_prefijo = 28

    ruleNames =  [ "programa", "declaracion", "func_decl", "parametros", 
                   "parametro", "tipo", "bloque", "sentencia", "var_decl", 
                   "asignacion", "if_stmt", "while_stmt", "return_stmt", 
                   "print_stmt", "expr_stmt", "expr", "logical_or", "logical_and", 
                   "equality", "comparison", "addition", "multiplication", 
                   "unary", "call", "argumentos", "primary", "compuesto", 
                   "prefijo_opt", "prefijo" ]

    EOF = Token.EOF
    FUNC=1
    IF=2
    ELSE=3
    WHILE=4
    RETURN=5
    PRINT=6
    TYPE_INT=7
    TYPE_FLOAT=8
    TYPE_STRING=9
    TYPE_BOOL=10
    TYPE_COMPUESTO=11
    BOOL_TRUE=12
    BOOL_FALSE=13
    AND=14
    OR=15
    NOT=16
    FUNCION=17
    CONECTOR=18
    MONO=19
    DI=20
    TRI=21
    TETRA=22
    PENTA=23
    HEXA=24
    HEPTA=25
    ELEMENTO=26
    IGUAL_IGUAL=27
    DIFERENTE=28
    MAYOR_IGUAL=29
    MENOR_IGUAL=30
    MAYOR=31
    MENOR=32
    ASIGNACION=33
    MAS=34
    MENOS=35
    MULT=36
    DIV=37
    DOS_PUNTOS=38
    PUNTO_COMA=39
    COMA=40
    PAREN_IZQ=41
    PAREN_DER=42
    LLAVE_IZQ=43
    LLAVE_DER=44
    STRING=45
    NUMERO_FLOAT=46
    ID_INVALIDO=47
    NUMERO_INT=48
    ID=49
    COMMENT=50
    WS=51
    ERROR=52

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(QuimicaParser.EOF, 0)

        def declaracion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuimicaParser.DeclaracionContext)
            else:
                return self.getTypedRuleContext(QuimicaParser.DeclaracionContext,i)


        def getRuleIndex(self):
            return QuimicaParser.RULE_programa

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrograma" ):
                listener.enterPrograma(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrograma" ):
                listener.exitPrograma(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrograma" ):
                return visitor.visitPrograma(self)
            else:
                return visitor.visitChildren(self)




    def programa(self):

        localctx = QuimicaParser.ProgramaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_programa)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 61
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 961007589212150) != 0):
                self.state = 58
                self.declaracion()
                self.state = 63
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 64
            self.match(QuimicaParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclaracionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def func_decl(self):
            return self.getTypedRuleContext(QuimicaParser.Func_declContext,0)


        def sentencia(self):
            return self.getTypedRuleContext(QuimicaParser.SentenciaContext,0)


        def getRuleIndex(self):
            return QuimicaParser.RULE_declaracion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDeclaracion" ):
                listener.enterDeclaracion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDeclaracion" ):
                listener.exitDeclaracion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclaracion" ):
                return visitor.visitDeclaracion(self)
            else:
                return visitor.visitChildren(self)




    def declaracion(self):

        localctx = QuimicaParser.DeclaracionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_declaracion)
        try:
            self.state = 68
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 66
                self.func_decl()
                pass
            elif token in [2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 16, 17, 19, 20, 21, 22, 23, 24, 25, 35, 41, 43, 45, 46, 48, 49]:
                self.enterOuterAlt(localctx, 2)
                self.state = 67
                self.sentencia()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Func_declContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FUNC(self):
            return self.getToken(QuimicaParser.FUNC, 0)

        def ID(self):
            return self.getToken(QuimicaParser.ID, 0)

        def PAREN_IZQ(self):
            return self.getToken(QuimicaParser.PAREN_IZQ, 0)

        def PAREN_DER(self):
            return self.getToken(QuimicaParser.PAREN_DER, 0)

        def bloque(self):
            return self.getTypedRuleContext(QuimicaParser.BloqueContext,0)


        def parametros(self):
            return self.getTypedRuleContext(QuimicaParser.ParametrosContext,0)


        def DOS_PUNTOS(self):
            return self.getToken(QuimicaParser.DOS_PUNTOS, 0)

        def tipo(self):
            return self.getTypedRuleContext(QuimicaParser.TipoContext,0)


        def getRuleIndex(self):
            return QuimicaParser.RULE_func_decl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFunc_decl" ):
                listener.enterFunc_decl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFunc_decl" ):
                listener.exitFunc_decl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFunc_decl" ):
                return visitor.visitFunc_decl(self)
            else:
                return visitor.visitChildren(self)




    def func_decl(self):

        localctx = QuimicaParser.Func_declContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_func_decl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 70
            self.match(QuimicaParser.FUNC)
            self.state = 71
            self.match(QuimicaParser.ID)
            self.state = 72
            self.match(QuimicaParser.PAREN_IZQ)
            self.state = 74
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 562949953425280) != 0):
                self.state = 73
                self.parametros()


            self.state = 76
            self.match(QuimicaParser.PAREN_DER)
            self.state = 79
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==38:
                self.state = 77
                self.match(QuimicaParser.DOS_PUNTOS)
                self.state = 78
                self.tipo()


            self.state = 81
            self.bloque()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParametrosContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def parametro(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuimicaParser.ParametroContext)
            else:
                return self.getTypedRuleContext(QuimicaParser.ParametroContext,i)


        def COMA(self, i:int=None):
            if i is None:
                return self.getTokens(QuimicaParser.COMA)
            else:
                return self.getToken(QuimicaParser.COMA, i)

        def getRuleIndex(self):
            return QuimicaParser.RULE_parametros

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParametros" ):
                listener.enterParametros(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParametros" ):
                listener.exitParametros(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParametros" ):
                return visitor.visitParametros(self)
            else:
                return visitor.visitChildren(self)




    def parametros(self):

        localctx = QuimicaParser.ParametrosContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_parametros)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 83
            self.parametro()
            self.state = 88
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==40:
                self.state = 84
                self.match(QuimicaParser.COMA)
                self.state = 85
                self.parametro()
                self.state = 90
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParametroContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(QuimicaParser.ID, 0)

        def tipo(self):
            return self.getTypedRuleContext(QuimicaParser.TipoContext,0)


        def getRuleIndex(self):
            return QuimicaParser.RULE_parametro

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParametro" ):
                listener.enterParametro(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParametro" ):
                listener.exitParametro(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParametro" ):
                return visitor.visitParametro(self)
            else:
                return visitor.visitChildren(self)




    def parametro(self):

        localctx = QuimicaParser.ParametroContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_parametro)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 92
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 3968) != 0):
                self.state = 91
                self.tipo()


            self.state = 94
            self.match(QuimicaParser.ID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TipoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def TYPE_INT(self):
            return self.getToken(QuimicaParser.TYPE_INT, 0)

        def TYPE_FLOAT(self):
            return self.getToken(QuimicaParser.TYPE_FLOAT, 0)

        def TYPE_STRING(self):
            return self.getToken(QuimicaParser.TYPE_STRING, 0)

        def TYPE_BOOL(self):
            return self.getToken(QuimicaParser.TYPE_BOOL, 0)

        def TYPE_COMPUESTO(self):
            return self.getToken(QuimicaParser.TYPE_COMPUESTO, 0)

        def getRuleIndex(self):
            return QuimicaParser.RULE_tipo

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTipo" ):
                listener.enterTipo(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTipo" ):
                listener.exitTipo(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTipo" ):
                return visitor.visitTipo(self)
            else:
                return visitor.visitChildren(self)




    def tipo(self):

        localctx = QuimicaParser.TipoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_tipo)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 96
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 3968) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BloqueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LLAVE_IZQ(self):
            return self.getToken(QuimicaParser.LLAVE_IZQ, 0)

        def LLAVE_DER(self):
            return self.getToken(QuimicaParser.LLAVE_DER, 0)

        def sentencia(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuimicaParser.SentenciaContext)
            else:
                return self.getTypedRuleContext(QuimicaParser.SentenciaContext,i)


        def getRuleIndex(self):
            return QuimicaParser.RULE_bloque

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBloque" ):
                listener.enterBloque(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBloque" ):
                listener.exitBloque(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBloque" ):
                return visitor.visitBloque(self)
            else:
                return visitor.visitChildren(self)




    def bloque(self):

        localctx = QuimicaParser.BloqueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_bloque)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 98
            self.match(QuimicaParser.LLAVE_IZQ)
            self.state = 102
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 961007589212148) != 0):
                self.state = 99
                self.sentencia()
                self.state = 104
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 105
            self.match(QuimicaParser.LLAVE_DER)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentenciaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def var_decl(self):
            return self.getTypedRuleContext(QuimicaParser.Var_declContext,0)


        def asignacion(self):
            return self.getTypedRuleContext(QuimicaParser.AsignacionContext,0)


        def if_stmt(self):
            return self.getTypedRuleContext(QuimicaParser.If_stmtContext,0)


        def while_stmt(self):
            return self.getTypedRuleContext(QuimicaParser.While_stmtContext,0)


        def return_stmt(self):
            return self.getTypedRuleContext(QuimicaParser.Return_stmtContext,0)


        def print_stmt(self):
            return self.getTypedRuleContext(QuimicaParser.Print_stmtContext,0)


        def expr_stmt(self):
            return self.getTypedRuleContext(QuimicaParser.Expr_stmtContext,0)


        def bloque(self):
            return self.getTypedRuleContext(QuimicaParser.BloqueContext,0)


        def getRuleIndex(self):
            return QuimicaParser.RULE_sentencia

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSentencia" ):
                listener.enterSentencia(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSentencia" ):
                listener.exitSentencia(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentencia" ):
                return visitor.visitSentencia(self)
            else:
                return visitor.visitChildren(self)




    def sentencia(self):

        localctx = QuimicaParser.SentenciaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_sentencia)
        try:
            self.state = 115
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 107
                self.var_decl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 108
                self.asignacion()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 109
                self.if_stmt()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 110
                self.while_stmt()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 111
                self.return_stmt()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 112
                self.print_stmt()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 113
                self.expr_stmt()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 114
                self.bloque()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Var_declContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def tipo(self):
            return self.getTypedRuleContext(QuimicaParser.TipoContext,0)


        def ID(self):
            return self.getToken(QuimicaParser.ID, 0)

        def PUNTO_COMA(self):
            return self.getToken(QuimicaParser.PUNTO_COMA, 0)

        def ASIGNACION(self):
            return self.getToken(QuimicaParser.ASIGNACION, 0)

        def expr(self):
            return self.getTypedRuleContext(QuimicaParser.ExprContext,0)


        def getRuleIndex(self):
            return QuimicaParser.RULE_var_decl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVar_decl" ):
                listener.enterVar_decl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVar_decl" ):
                listener.exitVar_decl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVar_decl" ):
                return visitor.visitVar_decl(self)
            else:
                return visitor.visitChildren(self)




    def var_decl(self):

        localctx = QuimicaParser.Var_declContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_var_decl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 117
            self.tipo()
            self.state = 118
            self.match(QuimicaParser.ID)
            self.state = 121
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==33:
                self.state = 119
                self.match(QuimicaParser.ASIGNACION)
                self.state = 120
                self.expr()


            self.state = 123
            self.match(QuimicaParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AsignacionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(QuimicaParser.ID, 0)

        def ASIGNACION(self):
            return self.getToken(QuimicaParser.ASIGNACION, 0)

        def expr(self):
            return self.getTypedRuleContext(QuimicaParser.ExprContext,0)


        def PUNTO_COMA(self):
            return self.getToken(QuimicaParser.PUNTO_COMA, 0)

        def getRuleIndex(self):
            return QuimicaParser.RULE_asignacion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAsignacion" ):
                listener.enterAsignacion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAsignacion" ):
                listener.exitAsignacion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAsignacion" ):
                return visitor.visitAsignacion(self)
            else:
                return visitor.visitChildren(self)




    def asignacion(self):

        localctx = QuimicaParser.AsignacionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_asignacion)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 125
            self.match(QuimicaParser.ID)
            self.state = 126
            self.match(QuimicaParser.ASIGNACION)
            self.state = 127
            self.expr()
            self.state = 128
            self.match(QuimicaParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class If_stmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IF(self):
            return self.getToken(QuimicaParser.IF, 0)

        def expr(self):
            return self.getTypedRuleContext(QuimicaParser.ExprContext,0)


        def bloque(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuimicaParser.BloqueContext)
            else:
                return self.getTypedRuleContext(QuimicaParser.BloqueContext,i)


        def ELSE(self):
            return self.getToken(QuimicaParser.ELSE, 0)

        def if_stmt(self):
            return self.getTypedRuleContext(QuimicaParser.If_stmtContext,0)


        def getRuleIndex(self):
            return QuimicaParser.RULE_if_stmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIf_stmt" ):
                listener.enterIf_stmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIf_stmt" ):
                listener.exitIf_stmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIf_stmt" ):
                return visitor.visitIf_stmt(self)
            else:
                return visitor.visitChildren(self)




    def if_stmt(self):

        localctx = QuimicaParser.If_stmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_if_stmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 130
            self.match(QuimicaParser.IF)
            self.state = 131
            self.expr()
            self.state = 132
            self.bloque()
            self.state = 138
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==3:
                self.state = 133
                self.match(QuimicaParser.ELSE)
                self.state = 136
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [2]:
                    self.state = 134
                    self.if_stmt()
                    pass
                elif token in [43]:
                    self.state = 135
                    self.bloque()
                    pass
                else:
                    raise NoViableAltException(self)



        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class While_stmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WHILE(self):
            return self.getToken(QuimicaParser.WHILE, 0)

        def expr(self):
            return self.getTypedRuleContext(QuimicaParser.ExprContext,0)


        def bloque(self):
            return self.getTypedRuleContext(QuimicaParser.BloqueContext,0)


        def getRuleIndex(self):
            return QuimicaParser.RULE_while_stmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWhile_stmt" ):
                listener.enterWhile_stmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWhile_stmt" ):
                listener.exitWhile_stmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhile_stmt" ):
                return visitor.visitWhile_stmt(self)
            else:
                return visitor.visitChildren(self)




    def while_stmt(self):

        localctx = QuimicaParser.While_stmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_while_stmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 140
            self.match(QuimicaParser.WHILE)
            self.state = 141
            self.expr()
            self.state = 142
            self.bloque()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Return_stmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RETURN(self):
            return self.getToken(QuimicaParser.RETURN, 0)

        def PUNTO_COMA(self):
            return self.getToken(QuimicaParser.PUNTO_COMA, 0)

        def expr(self):
            return self.getTypedRuleContext(QuimicaParser.ExprContext,0)


        def getRuleIndex(self):
            return QuimicaParser.RULE_return_stmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterReturn_stmt" ):
                listener.enterReturn_stmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitReturn_stmt" ):
                listener.exitReturn_stmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReturn_stmt" ):
                return visitor.visitReturn_stmt(self)
            else:
                return visitor.visitChildren(self)




    def return_stmt(self):

        localctx = QuimicaParser.Return_stmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_return_stmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 144
            self.match(QuimicaParser.RETURN)
            self.state = 146
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 952211496185856) != 0):
                self.state = 145
                self.expr()


            self.state = 148
            self.match(QuimicaParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Print_stmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def PRINT(self):
            return self.getToken(QuimicaParser.PRINT, 0)

        def PAREN_IZQ(self):
            return self.getToken(QuimicaParser.PAREN_IZQ, 0)

        def PAREN_DER(self):
            return self.getToken(QuimicaParser.PAREN_DER, 0)

        def PUNTO_COMA(self):
            return self.getToken(QuimicaParser.PUNTO_COMA, 0)

        def argumentos(self):
            return self.getTypedRuleContext(QuimicaParser.ArgumentosContext,0)


        def getRuleIndex(self):
            return QuimicaParser.RULE_print_stmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrint_stmt" ):
                listener.enterPrint_stmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrint_stmt" ):
                listener.exitPrint_stmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrint_stmt" ):
                return visitor.visitPrint_stmt(self)
            else:
                return visitor.visitChildren(self)




    def print_stmt(self):

        localctx = QuimicaParser.Print_stmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_print_stmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 150
            self.match(QuimicaParser.PRINT)
            self.state = 151
            self.match(QuimicaParser.PAREN_IZQ)
            self.state = 153
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 952211496185856) != 0):
                self.state = 152
                self.argumentos()


            self.state = 155
            self.match(QuimicaParser.PAREN_DER)
            self.state = 156
            self.match(QuimicaParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Expr_stmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(QuimicaParser.ExprContext,0)


        def PUNTO_COMA(self):
            return self.getToken(QuimicaParser.PUNTO_COMA, 0)

        def getRuleIndex(self):
            return QuimicaParser.RULE_expr_stmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpr_stmt" ):
                listener.enterExpr_stmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpr_stmt" ):
                listener.exitExpr_stmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpr_stmt" ):
                return visitor.visitExpr_stmt(self)
            else:
                return visitor.visitChildren(self)




    def expr_stmt(self):

        localctx = QuimicaParser.Expr_stmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_expr_stmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 158
            self.expr()
            self.state = 159
            self.match(QuimicaParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def logical_or(self):
            return self.getTypedRuleContext(QuimicaParser.Logical_orContext,0)


        def getRuleIndex(self):
            return QuimicaParser.RULE_expr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpr" ):
                listener.enterExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpr" ):
                listener.exitExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpr" ):
                return visitor.visitExpr(self)
            else:
                return visitor.visitChildren(self)




    def expr(self):

        localctx = QuimicaParser.ExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_expr)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 161
            self.logical_or()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Logical_orContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def logical_and(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuimicaParser.Logical_andContext)
            else:
                return self.getTypedRuleContext(QuimicaParser.Logical_andContext,i)


        def OR(self, i:int=None):
            if i is None:
                return self.getTokens(QuimicaParser.OR)
            else:
                return self.getToken(QuimicaParser.OR, i)

        def getRuleIndex(self):
            return QuimicaParser.RULE_logical_or

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLogical_or" ):
                listener.enterLogical_or(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLogical_or" ):
                listener.exitLogical_or(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLogical_or" ):
                return visitor.visitLogical_or(self)
            else:
                return visitor.visitChildren(self)




    def logical_or(self):

        localctx = QuimicaParser.Logical_orContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_logical_or)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 163
            self.logical_and()
            self.state = 168
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==15:
                self.state = 164
                self.match(QuimicaParser.OR)
                self.state = 165
                self.logical_and()
                self.state = 170
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Logical_andContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def equality(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuimicaParser.EqualityContext)
            else:
                return self.getTypedRuleContext(QuimicaParser.EqualityContext,i)


        def AND(self, i:int=None):
            if i is None:
                return self.getTokens(QuimicaParser.AND)
            else:
                return self.getToken(QuimicaParser.AND, i)

        def getRuleIndex(self):
            return QuimicaParser.RULE_logical_and

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLogical_and" ):
                listener.enterLogical_and(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLogical_and" ):
                listener.exitLogical_and(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLogical_and" ):
                return visitor.visitLogical_and(self)
            else:
                return visitor.visitChildren(self)




    def logical_and(self):

        localctx = QuimicaParser.Logical_andContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_logical_and)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 171
            self.equality()
            self.state = 176
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==14:
                self.state = 172
                self.match(QuimicaParser.AND)
                self.state = 173
                self.equality()
                self.state = 178
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EqualityContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def comparison(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuimicaParser.ComparisonContext)
            else:
                return self.getTypedRuleContext(QuimicaParser.ComparisonContext,i)


        def IGUAL_IGUAL(self, i:int=None):
            if i is None:
                return self.getTokens(QuimicaParser.IGUAL_IGUAL)
            else:
                return self.getToken(QuimicaParser.IGUAL_IGUAL, i)

        def DIFERENTE(self, i:int=None):
            if i is None:
                return self.getTokens(QuimicaParser.DIFERENTE)
            else:
                return self.getToken(QuimicaParser.DIFERENTE, i)

        def getRuleIndex(self):
            return QuimicaParser.RULE_equality

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEquality" ):
                listener.enterEquality(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEquality" ):
                listener.exitEquality(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEquality" ):
                return visitor.visitEquality(self)
            else:
                return visitor.visitChildren(self)




    def equality(self):

        localctx = QuimicaParser.EqualityContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_equality)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 179
            self.comparison()
            self.state = 184
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==27 or _la==28:
                self.state = 180
                _la = self._input.LA(1)
                if not(_la==27 or _la==28):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 181
                self.comparison()
                self.state = 186
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ComparisonContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def addition(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuimicaParser.AdditionContext)
            else:
                return self.getTypedRuleContext(QuimicaParser.AdditionContext,i)


        def MAYOR(self, i:int=None):
            if i is None:
                return self.getTokens(QuimicaParser.MAYOR)
            else:
                return self.getToken(QuimicaParser.MAYOR, i)

        def MENOR(self, i:int=None):
            if i is None:
                return self.getTokens(QuimicaParser.MENOR)
            else:
                return self.getToken(QuimicaParser.MENOR, i)

        def MAYOR_IGUAL(self, i:int=None):
            if i is None:
                return self.getTokens(QuimicaParser.MAYOR_IGUAL)
            else:
                return self.getToken(QuimicaParser.MAYOR_IGUAL, i)

        def MENOR_IGUAL(self, i:int=None):
            if i is None:
                return self.getTokens(QuimicaParser.MENOR_IGUAL)
            else:
                return self.getToken(QuimicaParser.MENOR_IGUAL, i)

        def getRuleIndex(self):
            return QuimicaParser.RULE_comparison

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComparison" ):
                listener.enterComparison(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComparison" ):
                listener.exitComparison(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComparison" ):
                return visitor.visitComparison(self)
            else:
                return visitor.visitChildren(self)




    def comparison(self):

        localctx = QuimicaParser.ComparisonContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_comparison)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 187
            self.addition()
            self.state = 192
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 8053063680) != 0):
                self.state = 188
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 8053063680) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 189
                self.addition()
                self.state = 194
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AdditionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def multiplication(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuimicaParser.MultiplicationContext)
            else:
                return self.getTypedRuleContext(QuimicaParser.MultiplicationContext,i)


        def MAS(self, i:int=None):
            if i is None:
                return self.getTokens(QuimicaParser.MAS)
            else:
                return self.getToken(QuimicaParser.MAS, i)

        def MENOS(self, i:int=None):
            if i is None:
                return self.getTokens(QuimicaParser.MENOS)
            else:
                return self.getToken(QuimicaParser.MENOS, i)

        def getRuleIndex(self):
            return QuimicaParser.RULE_addition

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAddition" ):
                listener.enterAddition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAddition" ):
                listener.exitAddition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAddition" ):
                return visitor.visitAddition(self)
            else:
                return visitor.visitChildren(self)




    def addition(self):

        localctx = QuimicaParser.AdditionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_addition)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 195
            self.multiplication()
            self.state = 200
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==34 or _la==35:
                self.state = 196
                _la = self._input.LA(1)
                if not(_la==34 or _la==35):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 197
                self.multiplication()
                self.state = 202
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MultiplicationContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unary(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuimicaParser.UnaryContext)
            else:
                return self.getTypedRuleContext(QuimicaParser.UnaryContext,i)


        def MULT(self, i:int=None):
            if i is None:
                return self.getTokens(QuimicaParser.MULT)
            else:
                return self.getToken(QuimicaParser.MULT, i)

        def DIV(self, i:int=None):
            if i is None:
                return self.getTokens(QuimicaParser.DIV)
            else:
                return self.getToken(QuimicaParser.DIV, i)

        def getRuleIndex(self):
            return QuimicaParser.RULE_multiplication

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMultiplication" ):
                listener.enterMultiplication(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMultiplication" ):
                listener.exitMultiplication(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMultiplication" ):
                return visitor.visitMultiplication(self)
            else:
                return visitor.visitChildren(self)




    def multiplication(self):

        localctx = QuimicaParser.MultiplicationContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_multiplication)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 203
            self.unary()
            self.state = 208
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==36 or _la==37:
                self.state = 204
                _la = self._input.LA(1)
                if not(_la==36 or _la==37):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 205
                self.unary()
                self.state = 210
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class UnaryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unary(self):
            return self.getTypedRuleContext(QuimicaParser.UnaryContext,0)


        def NOT(self):
            return self.getToken(QuimicaParser.NOT, 0)

        def MENOS(self):
            return self.getToken(QuimicaParser.MENOS, 0)

        def call(self):
            return self.getTypedRuleContext(QuimicaParser.CallContext,0)


        def getRuleIndex(self):
            return QuimicaParser.RULE_unary

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterUnary" ):
                listener.enterUnary(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitUnary" ):
                listener.exitUnary(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnary" ):
                return visitor.visitUnary(self)
            else:
                return visitor.visitChildren(self)




    def unary(self):

        localctx = QuimicaParser.UnaryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_unary)
        self._la = 0 # Token type
        try:
            self.state = 214
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [16, 35]:
                self.enterOuterAlt(localctx, 1)
                self.state = 211
                _la = self._input.LA(1)
                if not(_la==16 or _la==35):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 212
                self.unary()
                pass
            elif token in [12, 13, 17, 19, 20, 21, 22, 23, 24, 25, 41, 45, 46, 48, 49]:
                self.enterOuterAlt(localctx, 2)
                self.state = 213
                self.call()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CallContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def primary(self):
            return self.getTypedRuleContext(QuimicaParser.PrimaryContext,0)


        def PAREN_IZQ(self):
            return self.getToken(QuimicaParser.PAREN_IZQ, 0)

        def PAREN_DER(self):
            return self.getToken(QuimicaParser.PAREN_DER, 0)

        def argumentos(self):
            return self.getTypedRuleContext(QuimicaParser.ArgumentosContext,0)


        def getRuleIndex(self):
            return QuimicaParser.RULE_call

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCall" ):
                listener.enterCall(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCall" ):
                listener.exitCall(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCall" ):
                return visitor.visitCall(self)
            else:
                return visitor.visitChildren(self)




    def call(self):

        localctx = QuimicaParser.CallContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_call)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 216
            self.primary()
            self.state = 222
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==41:
                self.state = 217
                self.match(QuimicaParser.PAREN_IZQ)
                self.state = 219
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 952211496185856) != 0):
                    self.state = 218
                    self.argumentos()


                self.state = 221
                self.match(QuimicaParser.PAREN_DER)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArgumentosContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuimicaParser.ExprContext)
            else:
                return self.getTypedRuleContext(QuimicaParser.ExprContext,i)


        def COMA(self, i:int=None):
            if i is None:
                return self.getTokens(QuimicaParser.COMA)
            else:
                return self.getToken(QuimicaParser.COMA, i)

        def getRuleIndex(self):
            return QuimicaParser.RULE_argumentos

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArgumentos" ):
                listener.enterArgumentos(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArgumentos" ):
                listener.exitArgumentos(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArgumentos" ):
                return visitor.visitArgumentos(self)
            else:
                return visitor.visitChildren(self)




    def argumentos(self):

        localctx = QuimicaParser.ArgumentosContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_argumentos)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 224
            self.expr()
            self.state = 229
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==40:
                self.state = 225
                self.match(QuimicaParser.COMA)
                self.state = 226
                self.expr()
                self.state = 231
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrimaryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def compuesto(self):
            return self.getTypedRuleContext(QuimicaParser.CompuestoContext,0)


        def NUMERO_FLOAT(self):
            return self.getToken(QuimicaParser.NUMERO_FLOAT, 0)

        def NUMERO_INT(self):
            return self.getToken(QuimicaParser.NUMERO_INT, 0)

        def STRING(self):
            return self.getToken(QuimicaParser.STRING, 0)

        def BOOL_TRUE(self):
            return self.getToken(QuimicaParser.BOOL_TRUE, 0)

        def BOOL_FALSE(self):
            return self.getToken(QuimicaParser.BOOL_FALSE, 0)

        def ID(self):
            return self.getToken(QuimicaParser.ID, 0)

        def PAREN_IZQ(self):
            return self.getToken(QuimicaParser.PAREN_IZQ, 0)

        def expr(self):
            return self.getTypedRuleContext(QuimicaParser.ExprContext,0)


        def PAREN_DER(self):
            return self.getToken(QuimicaParser.PAREN_DER, 0)

        def getRuleIndex(self):
            return QuimicaParser.RULE_primary

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrimary" ):
                listener.enterPrimary(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrimary" ):
                listener.exitPrimary(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrimary" ):
                return visitor.visitPrimary(self)
            else:
                return visitor.visitChildren(self)




    def primary(self):

        localctx = QuimicaParser.PrimaryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_primary)
        try:
            self.state = 243
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [17, 19, 20, 21, 22, 23, 24, 25]:
                self.enterOuterAlt(localctx, 1)
                self.state = 232
                self.compuesto()
                pass
            elif token in [46]:
                self.enterOuterAlt(localctx, 2)
                self.state = 233
                self.match(QuimicaParser.NUMERO_FLOAT)
                pass
            elif token in [48]:
                self.enterOuterAlt(localctx, 3)
                self.state = 234
                self.match(QuimicaParser.NUMERO_INT)
                pass
            elif token in [45]:
                self.enterOuterAlt(localctx, 4)
                self.state = 235
                self.match(QuimicaParser.STRING)
                pass
            elif token in [12]:
                self.enterOuterAlt(localctx, 5)
                self.state = 236
                self.match(QuimicaParser.BOOL_TRUE)
                pass
            elif token in [13]:
                self.enterOuterAlt(localctx, 6)
                self.state = 237
                self.match(QuimicaParser.BOOL_FALSE)
                pass
            elif token in [49]:
                self.enterOuterAlt(localctx, 7)
                self.state = 238
                self.match(QuimicaParser.ID)
                pass
            elif token in [41]:
                self.enterOuterAlt(localctx, 8)
                self.state = 239
                self.match(QuimicaParser.PAREN_IZQ)
                self.state = 240
                self.expr()
                self.state = 241
                self.match(QuimicaParser.PAREN_DER)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CompuestoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def prefijo_opt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QuimicaParser.Prefijo_optContext)
            else:
                return self.getTypedRuleContext(QuimicaParser.Prefijo_optContext,i)


        def FUNCION(self):
            return self.getToken(QuimicaParser.FUNCION, 0)

        def CONECTOR(self):
            return self.getToken(QuimicaParser.CONECTOR, 0)

        def ELEMENTO(self):
            return self.getToken(QuimicaParser.ELEMENTO, 0)

        def getRuleIndex(self):
            return QuimicaParser.RULE_compuesto

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCompuesto" ):
                listener.enterCompuesto(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCompuesto" ):
                listener.exitCompuesto(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCompuesto" ):
                return visitor.visitCompuesto(self)
            else:
                return visitor.visitChildren(self)




    def compuesto(self):

        localctx = QuimicaParser.CompuestoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_compuesto)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 245
            self.prefijo_opt()
            self.state = 246
            self.match(QuimicaParser.FUNCION)
            self.state = 247
            self.match(QuimicaParser.CONECTOR)
            self.state = 248
            self.prefijo_opt()
            self.state = 249
            self.match(QuimicaParser.ELEMENTO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Prefijo_optContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def prefijo(self):
            return self.getTypedRuleContext(QuimicaParser.PrefijoContext,0)


        def getRuleIndex(self):
            return QuimicaParser.RULE_prefijo_opt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrefijo_opt" ):
                listener.enterPrefijo_opt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrefijo_opt" ):
                listener.exitPrefijo_opt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrefijo_opt" ):
                return visitor.visitPrefijo_opt(self)
            else:
                return visitor.visitChildren(self)




    def prefijo_opt(self):

        localctx = QuimicaParser.Prefijo_optContext(self, self._ctx, self.state)
        self.enterRule(localctx, 54, self.RULE_prefijo_opt)
        try:
            self.state = 253
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [19, 20, 21, 22, 23, 24, 25]:
                self.enterOuterAlt(localctx, 1)
                self.state = 251
                self.prefijo()
                pass
            elif token in [17, 26]:
                self.enterOuterAlt(localctx, 2)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrefijoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MONO(self):
            return self.getToken(QuimicaParser.MONO, 0)

        def DI(self):
            return self.getToken(QuimicaParser.DI, 0)

        def TRI(self):
            return self.getToken(QuimicaParser.TRI, 0)

        def TETRA(self):
            return self.getToken(QuimicaParser.TETRA, 0)

        def PENTA(self):
            return self.getToken(QuimicaParser.PENTA, 0)

        def HEXA(self):
            return self.getToken(QuimicaParser.HEXA, 0)

        def HEPTA(self):
            return self.getToken(QuimicaParser.HEPTA, 0)

        def getRuleIndex(self):
            return QuimicaParser.RULE_prefijo

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrefijo" ):
                listener.enterPrefijo(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrefijo" ):
                listener.exitPrefijo(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrefijo" ):
                return visitor.visitPrefijo(self)
            else:
                return visitor.visitChildren(self)




    def prefijo(self):

        localctx = QuimicaParser.PrefijoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 56, self.RULE_prefijo)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 255
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 66584576) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





