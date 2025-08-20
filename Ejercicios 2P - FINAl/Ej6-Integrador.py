# 6. Crear una lista de 5 elementos con input. Verificar si todos son mayores que 0 con un while de validación.

def validar_for(lista):
    contador=0
    for i in lista:
        if i > 0:
            contador+=1
    return contador == len(lista)
    #if contador == len(lista):
    #    return True #"Todos los elementos son mayores a 0"
    #else:
    #    return False #"Existen número negativos"

def validar_while(lista):
    contador = 0
    i = 0
    while i<len(lista):
        if (lista[i]) > 0:
            contador+=1
            i+=1
    return contador == len(lista)


def ingresar():
    numeros = []
    for i in range(1,6):
        num = int(input(f"Ingrese el {i}° número:"))
        numeros.append(num)
    return numeros

#print(validar_for(ingresar()))
print(validar_while(ingresar()))