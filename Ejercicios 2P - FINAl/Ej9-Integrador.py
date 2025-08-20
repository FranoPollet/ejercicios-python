# 9. Validar con while que un número ingresado sea positivo. Repetir hasta que lo sea.

def ingresar():
    num = int(input("Ingrese un número: "))
    num = validar(num)
    return print("Ingresaste: ",num)
def validar(num):
    while num <= 0:
        print("Ingresaste un número negativo\nVolvé a ingresar")
        num = int(input("Ingresa un número: "))
    return num
ingresar()
################################################################################

def ingreso():
    while True:
        num = int(input("Ingrese un número positivo: "))
        if num > 0:
            break
        print("Número NO Válido\nVolvé a ingresar")
    return print("Ingresaste: ",num)
ingreso()