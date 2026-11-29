"""
main.py — Punto de entrada
Programación de Sistemas de Base 1
U2 A3: Integración del Módulo de Gestión de Errores en un Scanner

Flujo completo:
  1. Se crea el manejador de errores (ErrorHandler)
  2. Se inyecta al Scanner
  3. Se ejecuta el análisis léxico
  4. Se imprimen errores y advertencias con contexto y puntero (ErrorReporter)
  5. Se valida el estado final: si hay errores, la ejecución se detiene
"""
from Scanner import Scanner
from error_handler import ErrorHandler, ErrorFatal
from error_reporter import ErrorReporter


# =====================================================================
# CÓDIGOS DE PRUEBA
# =====================================================================

# Caso 1: código correcto. Solo tiene una advertencia (090) que NO detiene el análisis
CODIGO_CORRECTO = """// Dibuja un cuadrado
lado = 100
repetir 4
    avanzar(lado)
    derecha(090)
fin_repetir
escribir("Listo:\\tcuadrado")"""

# Caso 2: errores léxicos (las líneas 3 a 5 tienen tabulador al inicio)
CODIGO_CON_ERRORES = """contador = 0
mientras (contador < 10)
\tcontador = contador + 1 @
\tescribir("valor: \\q")
\tx = 12abc
fin_mientras
escribir("sin cerrar"""

# Caso 3: tantos errores que se alcanza el límite y se lanza un error FATAL
CODIGO_FATAL = """x = 5 # 3
y = $ ~ ¿"""

# (título, código, límite de errores)
CASOS = [
    ("CASO 1: Código correcto (con una advertencia)", CODIGO_CORRECTO, 10),
    ("CASO 2: Código con errores léxicos", CODIGO_CON_ERRORES, 10),
    ("CASO 3: Error fatal por límite de errores (máximo 3)", CODIGO_FATAL, 3),
]


# =====================================================================
# FLUJO DE ANÁLISIS
# =====================================================================

def mostrar_codigo(codigo: str):
    for numero, linea in enumerate(codigo.split('\n'), start=1):
        print(f"  {numero:>3} | {linea}")


def mostrar_tokens(tokens):
    print(f"\n  {'LÍN:COL':<9}{'TIPO':<15}LEXEMA")
    for token in tokens:
        if not token.is_new_line():
            print(f"  {token.linea}:{token.columna:<7}{token.type.name:<15}{token.value!r}")


def analizar(titulo: str, codigo: str, max_errores: int):
    """Ejecuta el flujo completo. Regresa los tokens o None si la ejecución se detuvo."""
    print("\n" + "=" * 70)
    print(f" {titulo}")
    print("=" * 70)
    mostrar_codigo(codigo)

    # 1. Instanciar el manejador de errores
    error_handler = ErrorHandler(max_errores=max_errores)

    # 2. Inyectar el manejador al instanciar el Scanner
    scanner = Scanner(codigo, error_handler)

    # 3. Ejecutar el escaneo (solo un error FATAL lo interrumpe)
    try:
        tokens = scanner.scan_tokens()
    except ErrorFatal as fatal:
        tokens = scanner.tokens
        print(f"\n  ⛔ Análisis interrumpido: {fatal.error.error_codigo.descripcion}")

    # 4. Imprimir errores y advertencias con contexto y puntero (^)
    ErrorReporter.print_errors(error_handler.errores, error_handler.warnings, source_code=codigo)

    # 5. Validar el estado final: con errores, NO se continúa a la siguiente fase
    if error_handler.has_errores:
        print("\n❌ El análisis léxico encontró errores. La ejecución posterior se ha detenido.")
        return None

    if error_handler.has_warnings:
        print("\n⚠ Análisis léxico completado con advertencias.")
    else:
        print("\n✅ Análisis léxico completado sin errores.")

    print("   Tokens que pasan a la siguiente fase (parser):")
    mostrar_tokens(tokens)
    return tokens


def main():
    print("--- INICIANDO ANÁLISIS LÉXICO ---")

    resultados = []
    for titulo, codigo, max_errores in CASOS:
        tokens = analizar(titulo, codigo, max_errores)
        resultados.append((titulo, tokens is not None))

    print("\n" + "=" * 70)
    print(" RESUMEN")
    print("=" * 70)
    for titulo, continua in resultados:
        estado = "✅ continúa al parser" if continua else "❌ ejecución detenida"
        print(f"  {titulo:<55} {estado}")


if __name__ == "__main__":
    main()
