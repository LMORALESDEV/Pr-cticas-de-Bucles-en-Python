
numero1 = int(input("Ingrese el primer número: "))
numero2 = int(input("Ingrese el segundo número: "))
resultado = 0

while True:
    
    print("\nSeleccione una operación:")

    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        resultado = numero1 + numero2
        print(f"La suma es: {resultado}")
    elif opcion == 2:
        resultado = numero1 - numero2
        print(f"La resta es: {resultado}")
    elif opcion == 3:
        resultado = numero1 * numero2
        print(f"La multiplicación es: {resultado}")
    elif opcion == 4:
        if numero2 != 0:
            resultado = numero1 / numero2
            print(f"La división es: {resultado}")
        else:
            print("Error: División por cero no permitida.")
    elif opcion == 5:
        print("Saliendo del programa.")
        break