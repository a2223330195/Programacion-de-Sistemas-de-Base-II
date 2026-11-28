import sys
from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener
from QuimicaLexer import QuimicaLexer
from QuimicaParser import QuimicaParser


# Clase para interceptar errores sintácticos y evitar que el programa colapse
class QuimicaErrorListener(ErrorListener):
    def __init__(self):
        super(QuimicaErrorListener, self).__init__()
        self.errores_sintacticos = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        mensaje = f"Línea {line}, Columna {column}: Error de sintaxis cerca de '{offendingSymbol.text}'. Detalles: {msg}"
        self.errores_sintacticos.append(mensaje)


def main():
    nombre_archivo = sys.argv[1] if len(sys.argv) > 1 else "tests/valid/quimica.txt"

    try:
        # 1. Preparar la entrada y el Analizador Léxico
        input_stream = FileStream(nombre_archivo, encoding='utf-8')
        lexer = QuimicaLexer(input_stream)

        # 2. Conectar el flujo de tokens (Lexer -> Parser)
        stream = CommonTokenStream(lexer)

        # 3. Inicializar el Analizador Sintáctico
        parser = QuimicaParser(stream)

        # 4. Configurar el Manejo de Errores (Panic Mode / Recuperación)
        manejador_errores = QuimicaErrorListener()

        lexer.removeErrorListeners()
        parser.removeErrorListeners()
        lexer.addErrorListener(manejador_errores)
        parser.addErrorListener(manejador_errores)

        # 5. Iniciar el Análisis Sintáctico (Axioma inicial: programa)
        arbol = parser.programa()

        print("--- RESULTADOS DEL ANÁLISIS SINTÁCTICO ---")
        if len(manejador_errores.errores_sintacticos) == 0:
            print("✅ El programa es sintácticamente correcto. El árbol se generó con éxito.")
            # imprime el árbol sintáctico en consola:
            print(arbol.toStringTree(recog=parser))
        else:
            print(f"❌ Se encontraron {len(manejador_errores.errores_sintacticos)} error(es) sintácticos:")
            for err in manejador_errores.errores_sintacticos:
                print(f"  -> {err}")

    except Exception as e:
        print(f"Error crítico al procesar el archivo: {e}")


if __name__ == '__main__':
    main()