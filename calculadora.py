operador = int(input("Ingrese operador (1:suma, 2:resta, 3:multiplicacion, 4:division, 5:potencia): "))
num1 = int(input("Ingrese el primer número: "))
num2 = int(input("Ingrese el segundo número: "))
if operador == 1:
    resultado = num1 + num2
    print("El resultado de la suma es:", resultado)
elif operador == 2:
    resultado = num1 - num2
    print("El resultado de la resta es:", resultado)
elif operador == 3:
    resultado = num1 * num2
    print("El resultado de la multiplicación es:", resultado)
elif operador == 4:
    resultado = num1 / num2
    print("El resultado de la división es:", resultado)
elif operador == 5:
    resultado = num1 ** num2
    print("El resultado de la potencia es:", resultado)