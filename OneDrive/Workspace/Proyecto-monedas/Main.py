# Conversor de Monedas tipo Banco

def exchange_to_usd(cantidad, tasa):
    """Convierte moneda extranjera a dólares"""
    return cantidad * tasa


def exchange_from_usd(cantidad, tasa):
    """Convierte dólares a moneda extranjera"""
    return cantidad / tasa


def main():
    print("=== Banco - Conversor de Monedas ===\n")

    tasas = {
        "mexico": ("Peso mexicano", 0.058),
        "japon": ("Yen japonés", 0.0067),
        "colombia": ("Peso colombiano", 0.00025)
    }

    print("Monedas disponibles:")
    print("mexico")
    print("japon")
    print("colombia")

    moneda = input("\n¿De qué moneda quieres consultar el valor? ").lower()

    if moneda not in tasas:
        print("Moneda no válida.")
        return

    nombre, tasa = tasas[moneda]

    print(f"\n1 {nombre} equivale a {tasa} dólares.")

    print("\n¿Qué conversión deseas hacer?")
    print("1. Convertir a dólares")
    print("2. Convertir desde dólares")

    opcion = input("Selecciona una opción (1 o 2): ")

    if opcion == "1":
        cantidad = float(input(f"\n¿Cuántos {nombre}s deseas convertir a dólares? "))
        resultado = exchange_to_usd(cantidad, tasa)
        print(f"\n{cantidad} {nombre}s equivalen a {resultado:.2f} dólares.")

    elif opcion == "2":
        cantidad = float(input("\n¿Cuántos dólares deseas convertir? "))
        resultado = exchange_from_usd(cantidad, tasa)
        print(f"\n{cantidad} dólares equivalen a {resultado:.2f} {nombre}s.")

    else:
        print("Opción no válida.")


if __name__ == "__main__":
    main()