def verificar_edad(edad):
    edad = int(input("Ingrese su edad: "))
    if edad >= 18:
        return "Eres mayor de edad."
    elif edad < 18 and edad >= 0:
        return "Eres menor de edad."
    else:
        return "Edad no válida."