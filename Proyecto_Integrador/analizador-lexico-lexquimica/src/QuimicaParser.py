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
        4,1,23,48,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,1,0,1,0,1,0,1,0,1,1,1,1,1,1,1,1,3,1,23,8,1,1,2,1,2,1,2,1,2,3,2,
        29,8,2,1,3,1,3,1,3,1,3,1,3,1,4,1,4,1,4,1,4,1,4,1,4,1,5,1,5,3,5,44,
        8,5,1,6,1,6,1,6,0,0,7,0,2,4,6,8,10,12,0,1,1,0,3,9,43,0,14,1,0,0,
        0,2,22,1,0,0,0,4,28,1,0,0,0,6,30,1,0,0,0,8,35,1,0,0,0,10,43,1,0,
        0,0,12,45,1,0,0,0,14,15,3,4,2,0,15,16,3,2,1,0,16,17,5,0,0,1,17,1,
        1,0,0,0,18,19,3,4,2,0,19,20,3,2,1,0,20,23,1,0,0,0,21,23,1,0,0,0,
        22,18,1,0,0,0,22,21,1,0,0,0,23,3,1,0,0,0,24,29,3,6,3,0,25,26,3,8,
        4,0,26,27,5,12,0,0,27,29,1,0,0,0,28,24,1,0,0,0,28,25,1,0,0,0,29,
        5,1,0,0,0,30,31,5,18,0,0,31,32,5,11,0,0,32,33,3,8,4,0,33,34,5,12,
        0,0,34,7,1,0,0,0,35,36,3,10,5,0,36,37,5,1,0,0,37,38,5,2,0,0,38,39,
        3,10,5,0,39,40,5,10,0,0,40,9,1,0,0,0,41,44,3,12,6,0,42,44,1,0,0,
        0,43,41,1,0,0,0,43,42,1,0,0,0,44,11,1,0,0,0,45,46,7,0,0,0,46,13,
        1,0,0,0,3,22,28,43
    ]

class QuimicaParser ( Parser ):

    grammarFileName = "Quimica.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "<INVALID>", "'de'", "'mono'", "'di'", 
                     "'tri'", "'tetra'", "'penta'", "'hexa'", "'hepta'", 
                     "<INVALID>", "'='", "';'", "','", "'('", "')'", "'{'", 
                     "'}'" ]

    symbolicNames = [ "<INVALID>", "FUNCION", "CONECTOR", "MONO", "DI", 
                      "TRI", "TETRA", "PENTA", "HEXA", "HEPTA", "ELEMENTO", 
                      "ASIGNACION", "PUNTO_COMA", "COMA", "PAREN_IZQ", "PAREN_DER", 
                      "LLAVE_IZQ", "LLAVE_DER", "ID", "ID_INVALIDO", "NUMERO_FLOAT", 
                      "NUMERO_INT", "WS", "ERROR" ]

    RULE_programa = 0
    RULE_lista_instrucciones = 1
    RULE_instruccion = 2
    RULE_asignacion = 3
    RULE_compuesto = 4
    RULE_prefijo_opt = 5
    RULE_prefijo = 6

    ruleNames =  [ "programa", "lista_instrucciones", "instruccion", "asignacion", 
                   "compuesto", "prefijo_opt", "prefijo" ]

    EOF = Token.EOF
    FUNCION=1
    CONECTOR=2
    MONO=3
    DI=4
    TRI=5
    TETRA=6
    PENTA=7
    HEXA=8
    HEPTA=9
    ELEMENTO=10
    ASIGNACION=11
    PUNTO_COMA=12
    COMA=13
    PAREN_IZQ=14
    PAREN_DER=15
    LLAVE_IZQ=16
    LLAVE_DER=17
    ID=18
    ID_INVALIDO=19
    NUMERO_FLOAT=20
    NUMERO_INT=21
    WS=22
    ERROR=23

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

        def instruccion(self):
            return self.getTypedRuleContext(QuimicaParser.InstruccionContext,0)


        def lista_instrucciones(self):
            return self.getTypedRuleContext(QuimicaParser.Lista_instruccionesContext,0)


        def EOF(self):
            return self.getToken(QuimicaParser.EOF, 0)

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
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 14
            self.instruccion()
            self.state = 15
            self.lista_instrucciones()
            self.state = 16
            self.match(QuimicaParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Lista_instruccionesContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def instruccion(self):
            return self.getTypedRuleContext(QuimicaParser.InstruccionContext,0)


        def lista_instrucciones(self):
            return self.getTypedRuleContext(QuimicaParser.Lista_instruccionesContext,0)


        def getRuleIndex(self):
            return QuimicaParser.RULE_lista_instrucciones

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLista_instrucciones" ):
                listener.enterLista_instrucciones(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLista_instrucciones" ):
                listener.exitLista_instrucciones(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLista_instrucciones" ):
                return visitor.visitLista_instrucciones(self)
            else:
                return visitor.visitChildren(self)




    def lista_instrucciones(self):

        localctx = QuimicaParser.Lista_instruccionesContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_lista_instrucciones)
        try:
            self.state = 22
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1, 3, 4, 5, 6, 7, 8, 9, 18]:
                self.enterOuterAlt(localctx, 1)
                self.state = 18
                self.instruccion()
                self.state = 19
                self.lista_instrucciones()
                pass
            elif token in [-1]:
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


    class InstruccionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def asignacion(self):
            return self.getTypedRuleContext(QuimicaParser.AsignacionContext,0)


        def compuesto(self):
            return self.getTypedRuleContext(QuimicaParser.CompuestoContext,0)


        def PUNTO_COMA(self):
            return self.getToken(QuimicaParser.PUNTO_COMA, 0)

        def getRuleIndex(self):
            return QuimicaParser.RULE_instruccion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInstruccion" ):
                listener.enterInstruccion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInstruccion" ):
                listener.exitInstruccion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstruccion" ):
                return visitor.visitInstruccion(self)
            else:
                return visitor.visitChildren(self)




    def instruccion(self):

        localctx = QuimicaParser.InstruccionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_instruccion)
        try:
            self.state = 28
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [18]:
                self.enterOuterAlt(localctx, 1)
                self.state = 24
                self.asignacion()
                pass
            elif token in [1, 3, 4, 5, 6, 7, 8, 9]:
                self.enterOuterAlt(localctx, 2)
                self.state = 25
                self.compuesto()
                self.state = 26
                self.match(QuimicaParser.PUNTO_COMA)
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


    class AsignacionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(QuimicaParser.ID, 0)

        def ASIGNACION(self):
            return self.getToken(QuimicaParser.ASIGNACION, 0)

        def compuesto(self):
            return self.getTypedRuleContext(QuimicaParser.CompuestoContext,0)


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
        self.enterRule(localctx, 6, self.RULE_asignacion)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 30
            self.match(QuimicaParser.ID)
            self.state = 31
            self.match(QuimicaParser.ASIGNACION)
            self.state = 32
            self.compuesto()
            self.state = 33
            self.match(QuimicaParser.PUNTO_COMA)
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
        self.enterRule(localctx, 8, self.RULE_compuesto)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 35
            self.prefijo_opt()
            self.state = 36
            self.match(QuimicaParser.FUNCION)
            self.state = 37
            self.match(QuimicaParser.CONECTOR)
            self.state = 38
            self.prefijo_opt()
            self.state = 39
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
        self.enterRule(localctx, 10, self.RULE_prefijo_opt)
        try:
            self.state = 43
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [3, 4, 5, 6, 7, 8, 9]:
                self.enterOuterAlt(localctx, 1)
                self.state = 41
                self.prefijo()
                pass
            elif token in [1, 10]:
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
        self.enterRule(localctx, 12, self.RULE_prefijo)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 45
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1016) != 0)):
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





