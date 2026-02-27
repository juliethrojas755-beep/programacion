def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: No se puede dividir entre cero"
    return a / b


def mostrar_menu():
    print("\n--- CALCULADORA BÁSICA ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-5): ")

        if opcion == "5":
            print("Gracias por usar la calculadora 👋")
            break

        if opcion in ["1", "2", "3", "4"]:
            try:
                num1 = float(input("Ingresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))

                if opcion == "1":
                    print("Resultado:", sumar(num1, num2))
                elif opcion == "2":
                    print("Resultado:", restar(num1, num2))
                elif opcion == "3":
                    print("Resultado:", multiplicar(num1, num2))
                elif opcion == "4":
                    print("Resultado:", dividir(num1, num2))

            except ValueError:
                print("Error: Debes ingresar números válidos")
        else:
            print("Opción inválida. Intenta nuevamente.")


if __name__ == "__main__":
    main()