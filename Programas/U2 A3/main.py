from Traductor.Scanner.Scanner import Scanner
from Traductor.Error.ErrorHandler import ErrorHandler
from Traductor.Error.error_reporter import ErrorReporter


def main():

    pseudocode = '''
    avanzar 100
    girar 90

    resultado = 10 + 5 - 2 * 3 / 1 % 2
    resultado == 10
    resultado != 5
    resultado < 20
    resultado > 0
    resultado <= 15
    resultado >= 5
    @

    mensaje = "Cadena no cerrada
    '''

    #1 - Instanciar el manejador de errores
    error_handler = ErrorHandler()
    # 2 - Instanciar el Scanner pasando el error_handler
    scanner = Scanner(pseudocode, error_handler)
    # 3 - Escanear Tokens
    tokens = scanner.scan_tokens()

    #4 - Mostrar tokens reconocidos
    print("\n=== TOKENS GENERADOS ===")
    for token in tokens:
        print(token)

    #5 - Imprimir errores y advertencias formateados con contexto de código
    ErrorReporter.print_errors(error_handler.errores, error_handler.warnings, source_code=pseudocode)

    #6 - Resumen de estado
    if error_handler.has_errores:
        print("\n El análisis léxico encontró errores. La ejecución posterior se ha detenido.")
    else:
        print("\n Análisis léxico completado sin errores.")


if __name__ == "__main__":
    main()

'''
Salida de ejecución:
=== TOKENS GENERADOS ===
Token(TokenType.NUEVA_LINEA, '\n',linea=1,col=1)
Token(TokenType.SENTENCIA, 'avanzar',linea=2,col=4)
Token(TokenType.NUMERO, 100,linea=2,col=12)
Token(TokenType.NUEVA_LINEA, '\n',linea=2,col=15)
Token(TokenType.SENTENCIA, 'girar',linea=3,col=4)
Token(TokenType.NUMERO, 90,linea=3,col=10)
Token(TokenType.NUEVA_LINEA, '\n',linea=3,col=12)
Token(TokenType.NUEVA_LINEA, '\n',linea=4,col=0)
Token(TokenType.ID, 'resultado',linea=5,col=4)
Token(TokenType.ASIGNACION, '=',linea=5,col=14)
Token(TokenType.NUMERO, 10,linea=5,col=16)
Token(TokenType.SUMA, '+',linea=5,col=19)
Token(TokenType.NUMERO, 5,linea=5,col=21)
Token(TokenType.RESTA, '-',linea=5,col=23)
Token(TokenType.NUMERO, 2,linea=5,col=25)
Token(TokenType.MULTIPLICACION, '*',linea=5,col=27)
Token(TokenType.NUMERO, 3,linea=5,col=29)
Token(TokenType.DIVISION, '/',linea=5,col=31)
Token(TokenType.NUMERO, 1,linea=5,col=33)
Token(TokenType.MODULO, '%',linea=5,col=35)
Token(TokenType.NUMERO, 2,linea=5,col=37)
Token(TokenType.NUEVA_LINEA, '\n',linea=5,col=38)
Token(TokenType.ID, 'resultado',linea=6,col=4)
Token(TokenType.IGUAL, '==',linea=6,col=14)
Token(TokenType.NUMERO, 10,linea=6,col=17)
Token(TokenType.NUEVA_LINEA, '\n',linea=6,col=19)
Token(TokenType.ID, 'resultado',linea=7,col=4)
Token(TokenType.DIFERENTE, '!=',linea=7,col=14)
Token(TokenType.NUMERO, 5,linea=7,col=17)
Token(TokenType.NUEVA_LINEA, '\n',linea=7,col=18)
Token(TokenType.ID, 'resultado',linea=8,col=4)
Token(TokenType.MENOR, '<',linea=8,col=14)
Token(TokenType.NUMERO, 20,linea=8,col=16)
Token(TokenType.NUEVA_LINEA, '\n',linea=8,col=18)
Token(TokenType.ID, 'resultado',linea=9,col=4)
Token(TokenType.MAYOR, '>',linea=9,col=14)
Token(TokenType.NUMERO, 0,linea=9,col=16)
Token(TokenType.NUEVA_LINEA, '\n',linea=9,col=17)
Token(TokenType.ID, 'resultado',linea=10,col=4)
Token(TokenType.MENOR_IGUAL, '<=',linea=10,col=14)
Token(TokenType.NUMERO, 15,linea=10,col=17)
Token(TokenType.NUEVA_LINEA, '\n',linea=10,col=19)
Token(TokenType.ID, 'resultado',linea=11,col=4)
Token(TokenType.MAYOR_IGUAL, '>=',linea=11,col=14)
Token(TokenType.NUMERO, 5,linea=11,col=17)
Token(TokenType.NUEVA_LINEA, '\n',linea=11,col=18)
Token(TokenType.NUEVA_LINEA, '\n',linea=12,col=5)
Token(TokenType.NUEVA_LINEA, '\n',linea=13,col=0)
Token(TokenType.ID, 'mensaje',linea=14,col=4)
Token(TokenType.ASIGNACION, '=',linea=14,col=12)
Token(TokenType.EOF, '',linea=15,col=-18)

=== ERRORES ===
[Léxico] Error L001: Carácter no reconocido: '@' (Línea 12, Columna 4)
    @
   ^
[Léxico] Error L002: Cadena de texto sin cerrar (falta comilla de cierre) (Línea 14, Columna 14)
    mensaje = "Cadena no cerrada
             ^

Resumen: 2 error(es), 0 advertencia(s).

 El análisis léxico encontró errores. La ejecución posterior se ha detenido.
'''
