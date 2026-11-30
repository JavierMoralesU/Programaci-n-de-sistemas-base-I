from Traductor.Scanner.Scanner import Scanner
from Traductor.Error.ErrorHandler import ErrorHandler

def main():
    pseudocode = '''
    avanzar 100
    girar 90
    avanzar 100
    girar 90

    resultado = 10 + 5 - 2 * 3 / 1 % 2
    resultado == 10
    resultado != 5
    resultado < 20
    resultado > 0
    resultado <= 15
    
    Otros tokens: y o ! , . : ;
    ( ) { } [ ]
    fin_si fin_mientras fin_para fin_repetir
    
    '''
    # 1 - Instanciar el manejador de errores
    error_handler = ErrorHandler()
    # 2 - Instanciar el Scanner pasando el error_handler
    scanner = Scanner(pseudocode, error_handler)
    # 3 - Escanear Tokens
    tokens = scanner.scan_tokens()
    # 4 - Mostrar tokens reconocidos
    print("\n=== TOKENS GENERADOS ===")
    for token in tokens:
        print(token)

if __name__ == "__main__":
    main()
'''
Salida de ejecucuión:
=== TOKENS GENERADOS ===
Token(TokenType.NUEVA_LINEA, '\n',linea=1,col=1)
Token(TokenType.SENTENCIA, 'avanzar',linea=2,col=4)
Token(TokenType.NUMERO, 100,linea=2,col=12)
Token(TokenType.NUEVA_LINEA, '\n',linea=2,col=15)
Token(TokenType.SENTENCIA, 'girar',linea=3,col=4)
Token(TokenType.NUMERO, 90,linea=3,col=10)
Token(TokenType.NUEVA_LINEA, '\n',linea=3,col=12)
Token(TokenType.SENTENCIA, 'avanzar',linea=4,col=4)
Token(TokenType.NUMERO, 100,linea=4,col=12)
Token(TokenType.NUEVA_LINEA, '\n',linea=4,col=15)
Token(TokenType.SENTENCIA, 'girar',linea=5,col=4)
Token(TokenType.NUMERO, 90,linea=5,col=10)
Token(TokenType.NUEVA_LINEA, '\n',linea=5,col=12)
Token(TokenType.NUEVA_LINEA, '\n',linea=6,col=0)
Token(TokenType.ID, 'resultado',linea=7,col=4)
Token(TokenType.ASIGNACION, '=',linea=7,col=14)
Token(TokenType.NUMERO, 10,linea=7,col=16)
Token(TokenType.SUMA, '+',linea=7,col=19)
Token(TokenType.NUMERO, 5,linea=7,col=21)
Token(TokenType.RESTA, '-',linea=7,col=23)
Token(TokenType.NUMERO, 2,linea=7,col=25)
Token(TokenType.MULTIPLICACION, '*',linea=7,col=27)
Token(TokenType.NUMERO, 3,linea=7,col=29)
Token(TokenType.DIVISION, '/',linea=7,col=31)
Token(TokenType.NUMERO, 1,linea=7,col=33)
Token(TokenType.MODULO, '%',linea=7,col=35)
Token(TokenType.NUMERO, 2,linea=7,col=37)
Token(TokenType.NUEVA_LINEA, '\n',linea=7,col=38)
Token(TokenType.ID, 'resultado',linea=8,col=4)
Token(TokenType.IGUAL, '==',linea=8,col=14)
Token(TokenType.NUMERO, 10,linea=8,col=17)
Token(TokenType.NUEVA_LINEA, '\n',linea=8,col=19)
Token(TokenType.ID, 'resultado',linea=9,col=4)
Token(TokenType.DIFERENTE, '!=',linea=9,col=14)
Token(TokenType.NUMERO, 5,linea=9,col=17)
Token(TokenType.NUEVA_LINEA, '\n',linea=9,col=18)
Token(TokenType.ID, 'resultado',linea=10,col=4)
Token(TokenType.MENOR, '<',linea=10,col=14)
Token(TokenType.NUMERO, 20,linea=10,col=16)
Token(TokenType.NUEVA_LINEA, '\n',linea=10,col=18)
Token(TokenType.ID, 'resultado',linea=11,col=4)
Token(TokenType.MAYOR, '>',linea=11,col=14)
Token(TokenType.NUMERO, 0,linea=11,col=16)
Token(TokenType.NUEVA_LINEA, '\n',linea=11,col=17)
Token(TokenType.ID, 'resultado',linea=12,col=4)
Token(TokenType.MENOR_IGUAL, '<=',linea=12,col=14)
Token(TokenType.NUMERO, 15,linea=12,col=17)
Token(TokenType.NUEVA_LINEA, '\n',linea=12,col=19)
Token(TokenType.NUEVA_LINEA, '\n',linea=13,col=4)
Token(TokenType.ID, 'Otros',linea=14,col=4)
Token(TokenType.ID, 'tokens',linea=14,col=10)
Token(TokenType.DOS_PUNTOS, ':',linea=14,col=16)
Token(TokenType.AND, 'y',linea=14,col=18)
Token(TokenType.OR, 'o',linea=14,col=20)
Token(TokenType.NOT, '!',linea=14,col=22)
Token(TokenType.COMA, ',',linea=14,col=24)
Token(TokenType.PUNTO, '.',linea=14,col=26)
Token(TokenType.DOS_PUNTOS, ':',linea=14,col=28)
Token(TokenType.PUNTO_COMA, ';',linea=14,col=30)
Token(TokenType.NUEVA_LINEA, '\n',linea=14,col=31)
Token(TokenType.PAREN_IZQ, '(',linea=15,col=4)
Token(TokenType.PAREN_DER, ')',linea=15,col=6)
Token(TokenType.LLAVE_IZQ, '{',linea=15,col=8)
Token(TokenType.LLAVE_DER, '}',linea=15,col=10)
Token(TokenType.CORCHETE_IZQ, '[',linea=15,col=12)
Token(TokenType.CORCHETE_DER, ']',linea=15,col=14)
Token(TokenType.NUEVA_LINEA, '\n',linea=15,col=15)
Token(TokenType.FIN_SI, 'fin_si',linea=16,col=4)
Token(TokenType.FIN_MIENTRAS, 'fin_mientras',linea=16,col=11)
Token(TokenType.FIN_PARA, 'fin_para',linea=16,col=24)
Token(TokenType.FIN_REPETIR, 'fin_repetir',linea=16,col=33)
Token(TokenType.NUEVA_LINEA, '\n',linea=16,col=44)
Token(TokenType.NUEVA_LINEA, '\n',linea=17,col=4)
Token(TokenType.EOF, '',linea=18,col=3)
'''


