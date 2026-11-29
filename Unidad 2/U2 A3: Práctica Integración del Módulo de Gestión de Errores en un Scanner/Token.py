from typing import Any
from dataclasses import dataclass
from TokenTypes import (
    TokenType,
    OPERADORES,
    OPERADORES_ARITMETICOS,
    OPERADORES_COMPARACION,
    OPERADORES_LOGICOS,
    DELIMITADORES,
    AGRUPADORES,
    PALABRAS_CLAVE,
    PALABRAS_CIERRE,
)


@dataclass
class Token:
    type: TokenType
    value: Any
    linea: int
    columna: int = 1
    posicion: int = 0

    def __str__(self) -> str:
        return f"Token({self.type}, {repr(self.value)}, linea = {self.linea}, columna = {self.columna})"

    def __repr__(self) -> str:
        return (f"Token(type={self.type}, value={self.value!r}, "
                f"linea={self.linea}, columna={self.columna}, posicion={self.posicion})")

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Token):
            return False
        return self.type == other.type and self.value == other.value

    # =================================================================
    # MÉTODOS BASE (los usan todos los demás validadores)
    # =================================================================

    #token.is_type(TokenType.NUMERO)
    def is_type(self, token_type: TokenType) -> bool:
        return self.type == token_type

    #token.has_value("avanzar")
    def has_value(self, expected_value: Any) -> bool:
        return self.value == expected_value

    #token.matches(TokenType.NUMERO, 100)
    def matches(self, token_type: TokenType, value: Any = None) -> bool:
        if value is None:
            return self.is_type(token_type)
        return self.is_type(token_type) and self.has_value(value)

    # =================================================================
    # VALIDADORES DE GRUPO (por categoría)
    # Usan las categorías definidas una sola vez en TokenTypes.py
    # =================================================================

    def is_operator(self) -> bool:
        """Cualquier operador: aritmético, de comparación, lógico o asignación"""
        return self.type in OPERADORES

    def is_arithmetic_operator(self) -> bool:
        """+  -  *  /  %"""
        return self.type in OPERADORES_ARITMETICOS

    def is_comparison_operator(self) -> bool:
        """==  !=  <  >  <=  >="""
        return self.type in OPERADORES_COMPARACION

    def is_logical_operator(self) -> bool:
        """y  o  !"""
        return self.type in OPERADORES_LOGICOS

    def is_delimiter(self) -> bool:
        """,  .  ;  :"""
        return self.type in DELIMITADORES

    def is_grouping(self) -> bool:
        """( )  { }  [ ]"""
        return self.type in AGRUPADORES

    def is_keyword(self) -> bool:
        """Palabras clave de apertura, intermedias y de cierre"""
        return self.type in PALABRAS_CLAVE

    def is_closing_keyword(self) -> bool:
        """fin_si  fin_mientras  fin_para  fin_repetir"""
        return self.type in PALABRAS_CIERRE

    # =================================================================
    # TIPOS DE DATO, LITERALES Y ESPECIALES
    # =================================================================

    def is_sentence(self) -> bool:
        return self.is_type(TokenType.SENTENCIA)

    def is_numeric(self) -> bool:
        return self.is_type(TokenType.NUMERO)

    def is_identifier(self) -> bool:
        return self.is_type(TokenType.ID)

    def is_string(self) -> bool:
        return self.is_type(TokenType.CADENA)

    def is_boolean(self) -> bool:
        return self.is_type(TokenType.BOOLEANO)

    def is_color(self) -> bool:
        return self.is_type(TokenType.COLOR)

    def is_direction(self) -> bool:
        return self.is_type(TokenType.DIRECCION)

    def is_comment(self) -> bool:
        return self.is_type(TokenType.COMENTARIO)

    def is_new_line(self) -> bool:
        return self.is_type(TokenType.NUEVA_LINEA)

    def is_eof(self) -> bool:
        return self.is_type(TokenType.EOF)

    # =================================================================
    # OPERADORES: validadores individuales
    # =================================================================

    # Asignación
    def is_assignment(self) -> bool:
        return self.matches(TokenType.ASIGNACION, "=")

    # Aritméticos
    def is_addition(self) -> bool:
        return self.matches(TokenType.SUMA, "+")

    def is_subtraction(self) -> bool:
        return self.matches(TokenType.RESTA, "-")

    def is_multiplication(self) -> bool:
        return self.matches(TokenType.MULTIPLICACION, "*")

    def is_division(self) -> bool:
        return self.matches(TokenType.DIVISION, "/")

    def is_modulo(self) -> bool:
        return self.matches(TokenType.MODULO, "%")

    # Comparación
    def is_equal(self) -> bool:
        return self.matches(TokenType.IGUAL, "==")

    def is_different(self) -> bool:
        return self.matches(TokenType.DIFERENTE, "!=")

    def is_less(self) -> bool:
        return self.matches(TokenType.MENOR, "<")

    def is_greater(self) -> bool:
        return self.matches(TokenType.MAYOR, ">")

    def is_less_equal(self) -> bool:
        return self.matches(TokenType.MENOR_IGUAL, "<=")

    def is_greater_equal(self) -> bool:
        return self.matches(TokenType.MAYOR_IGUAL, ">=")

    # Lógicos
    def is_and(self) -> bool:
        return self.matches(TokenType.AND, "y")

    def is_or(self) -> bool:
        return self.matches(TokenType.OR, "o")

    def is_not(self) -> bool:
        return self.matches(TokenType.NOT, "!")

    # =================================================================
    # DELIMITADORES: validadores individuales
    # =================================================================

    def is_comma(self) -> bool:
        return self.matches(TokenType.COMA, ",")

    def is_dot(self) -> bool:
        return self.matches(TokenType.PUNTO, ".")

    def is_semicolon(self) -> bool:
        return self.matches(TokenType.PUNTO_COMA, ";")

    def is_colon(self) -> bool:
        return self.matches(TokenType.DOSPUNTOS, ":")

    # =================================================================
    # AGRUPACIÓN: validadores individuales
    # =================================================================

    def is_left_paren(self) -> bool:
        return self.matches(TokenType.PAREN_IZQ, "(")

    def is_right_paren(self) -> bool:
        return self.matches(TokenType.PAREN_DER, ")")

    def is_left_brace(self) -> bool:
        return self.matches(TokenType.LLAVE_IZQ, "{")

    def is_right_brace(self) -> bool:
        return self.matches(TokenType.LLAVE_DER, "}")

    def is_left_bracket(self) -> bool:
        return self.matches(TokenType.CORCHETE_IZQ, "[")

    def is_right_bracket(self) -> bool:
        return self.matches(TokenType.CORCHETE_DER, "]")

    # =================================================================
    # PALABRAS CLAVE DE ESTRUCTURAS DE CONTROL
    # =================================================================

    def is_if(self) -> bool:
        return self.matches(TokenType.SI, "si")

    def is_then(self) -> bool:
        return self.matches(TokenType.ENTONCES, "entonces")

    def is_else(self) -> bool:
        return self.matches(TokenType.SINO, "sino")

    def is_while(self) -> bool:
        return self.matches(TokenType.MIENTRAS, "mientras")

    def is_for(self) -> bool:
        return self.matches(TokenType.PARA, "para")

    def is_repeat(self) -> bool:
        return self.matches(TokenType.REPETIR, "repetir")

    def is_function(self) -> bool:
        return self.matches(TokenType.FUNCION, "funcion")

    # =================================================================
    # PALABRAS CLAVE DE CIERRE: validadores individuales
    # =================================================================

    def is_end_if(self) -> bool:
        return self.matches(TokenType.FIN_SI, "fin_si")

    def is_end_while(self) -> bool:
        return self.matches(TokenType.FIN_MIENTRAS, "fin_mientras")

    def is_end_for(self) -> bool:
        return self.matches(TokenType.FIN_PARA, "fin_para")

    def is_end_repeat(self) -> bool:
        return self.matches(TokenType.FIN_REPETIR, "fin_repetir")

    # =================================================================
    # CLASIFICACIÓN GENERAL (reutiliza los validadores de grupo)
    # =================================================================

    def categoria(self) -> str:
        """Devuelve el nombre de la categoría léxica del token"""
        if self.is_arithmetic_operator():
            return "Operador aritmético"
        if self.is_comparison_operator():
            return "Operador de comparación"
        if self.is_logical_operator():
            return "Operador lógico"
        if self.is_assignment():
            return "Operador de asignación"
        if self.is_delimiter():
            return "Delimitador"
        if self.is_grouping():
            return "Agrupación"
        if self.is_closing_keyword():
            return "Palabra clave de cierre"
        if self.is_keyword():
            return "Palabra clave"
        if self.is_numeric():
            return "Número"
        if self.is_string():
            return "Cadena"
        if self.is_boolean():
            return "Booleano"
        if self.is_sentence():
            return "Instrucción turtle"
        if self.is_color():
            return "Color"
        if self.is_direction():
            return "Dirección"
        if self.is_identifier():
            return "Identificador"
        if self.is_new_line():
            return "Nueva línea"
        if self.is_eof():
            return "Fin de archivo"
        return "Otro"
