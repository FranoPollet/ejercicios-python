# 8. Ingresar 5 números y contar cuántos son mayores al promedio de los ingresados.
numeros = []

def ingresar(lista):
    for i in range(1,6):
        num = int(input(f"Ingrese el número {i}: "))
        numeros.append(num)
    return numeros

def contar(lista):
    promedio = sum(lista)//len(lista)
    contador = 0
    mayores = []
    for i in lista:
        if i > promedio:
            contador += 1
            mayores.append(i)

    return print(f"Hay {contador} números mayores al promedio={promedio}: {mayores}")

ingresar(numeros)
contar(numeros)


