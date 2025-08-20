# 4. Crear un menú con match-case que permita elegir entre 3 opciones: sumar, restar o multiplicar dos números.

def menu():
    print("---- OPCIONES ----")
    print("1.SUMAR\n2.RESTAR\n3.MULTIPLICAR\n4.SALIR\n")

def opciones():
    while True:
        op = input("Ingrese su opción (1|2|3|4):")
        match op:
            case "1":
                print("1.SUMAR")
                #num1, num2 = ingresar()  ---> con esto deberíamos sacar el * de abajo y pasar como argumento el num1 y num2 sin ingresar
                print("Resultado = ", sumar(*ingresar()))
            case "2":
                print("2.RESTAR")
                #num1, num2 = ingresar()  ---> con esto deberíamos sacar el * de abajo
                print("Resultado = ", restar(*ingresar()))
            case "3":
                print("3.MULTIPLICAR")
                #num1, num2 = ingresar()  ---> con esto deberíamos sacar el * de abajo
                print("Resultado = ", multiplicar(*ingresar()))
            case "4":
                print("4.SALIR")
                break
            case _:
                print("Opción inválida, volvé a ingresar")

def ingresar():
    num1=float(input("Ingresa el primer número:"))
    num2=float(input("Ingresa el segundo número:"))
    return num1, num2

def sumar(num1, num2):
    return num1+num2

def restar(num1, num2):
    return num1-num2

def multiplicar(num1, num2):
    return num1*num2


menu()
opciones()