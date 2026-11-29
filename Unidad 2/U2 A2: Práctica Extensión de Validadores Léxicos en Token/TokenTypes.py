from enum import Enum, auto


class TokenType(Enum):
    #Instrucciones de Turtle
    SENTENCIA = auto()

    #Tipos de datos permitidos
    NUMERO = auto()
    CADENA = auto()
    BOOLEANO = auto()

    #Delimitadores
    COMA = auto()
    DOSPUNTOS = auto()
    PUNTO = auto()
    PUNTO_COMA = auto()

    #Operadores aritmeticos
    SUMA = auto()
    RESTA = auto()
    MULTIPLICACION = auto()
    DIVISION = auto()
    MODULO = auto()
    ASIGNACION = auto()

    #Operadores de comparacion
    IGUAL = auto()
    DIFERENTE = auto()
    MENOR = auto()
    MAYOR = auto()
    MENOR_IGUAL = auto()
    MAYOR_IGUAL = auto()

    #Operadores lógicos
    AND = auto()
    OR = auto()
    NOT = auto()

    #Estructuras de control
    SI = auto()
    ENTONCES = auto()
    SINO = auto()
    FIN_SI = auto()
    MIENTRAS = auto()
    FIN_MIENTRAS = auto()
    PARA = auto()
    FIN_PARA = auto()
    REPETIR = auto()
    FIN_REPETIR = auto()

    #Simbolo de agrupacion
    LLAVE_IZQ = auto()
    LLAVE_DER = auto()
    CORCHETE_IZQ = auto()
    CORCHETE_DER = auto()
    PAREN_IZQ = auto()
    PAREN_DER = auto()

    #Identificadores y funciones
    ID = auto()
    FUNCION = auto()

    #Literales especiales
    COLOR = auto()
    DIRECCION = auto()

    #Especiales
    COMENTARIO = auto()
    NUEVA_LINEA = auto()
    INDENT = auto()
    DEDENT = auto()
    EOF = auto()

    #Tokens adicionales
    PREGUNTA = auto()
    AMPERSAND = auto()


# =====================================================================
# CATEGORÍAS LÉXICAS
# Cada categoría se define UNA sola vez aquí. Los validadores de grupo
# de la clase Token (Token.py) las reutilizan, así no se repiten listas.
# =====================================================================

# Operadores aritméticos:  +  -  *  /  %
OPERADORES_ARITMETICOS = frozenset({
    TokenType.SUMA,
    TokenType.RESTA,
    TokenType.MULTIPLICACION,
    TokenType.DIVISION,
    TokenType.MODULO,
})

# Operadores de comparación:  ==  !=  <  >  <=  >=
OPERADORES_COMPARACION = frozenset({
    TokenType.IGUAL,
    TokenType.DIFERENTE,
    TokenType.MENOR,
    TokenType.MAYOR,
    TokenType.MENOR_IGUAL,
    TokenType.MAYOR_IGUAL,
})

# Operadores lógicos:  y  o  !
OPERADORES_LOGICOS = frozenset({
    TokenType.AND,
    TokenType.OR,
    TokenType.NOT,
})

# Todos los operadores (aritméticos + comparación + lógicos + asignación '=')
OPERADORES = (OPERADORES_ARITMETICOS
              | OPERADORES_COMPARACION
              | OPERADORES_LOGICOS
              | {TokenType.ASIGNACION})

# Delimitadores:  ,  .  ;  :
DELIMITADORES = frozenset({
    TokenType.COMA,
    TokenType.PUNTO,
    TokenType.PUNTO_COMA,
    TokenType.DOSPUNTOS,
})

# Símbolos de agrupación:  ( )  { }  [ ]
AGRUPADORES = frozenset({
    TokenType.PAREN_IZQ,
    TokenType.PAREN_DER,
    TokenType.LLAVE_IZQ,
    TokenType.LLAVE_DER,
    TokenType.CORCHETE_IZQ,
    TokenType.CORCHETE_DER,
})

# Palabras clave de cierre de las estructuras de control
PALABRAS_CIERRE = frozenset({
    TokenType.FIN_SI,
    TokenType.FIN_MIENTRAS,
    TokenType.FIN_PARA,
    TokenType.FIN_REPETIR,
})

# Todas las palabras clave (apertura, intermedias y de cierre)
PALABRAS_CLAVE = frozenset({
    TokenType.SI,
    TokenType.ENTONCES,
    TokenType.SINO,
    TokenType.MIENTRAS,
    TokenType.PARA,
    TokenType.REPETIR,
    TokenType.FUNCION,
}) | PALABRAS_CIERRE
