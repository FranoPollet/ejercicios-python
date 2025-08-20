# 13. Crear una lista de 8 elementos numéricos y mostrar los 3 mayores valores ordenados descendente.

def crear():
    elementos = []
    for i in range(1,9):
        num = int(input(f"Ingrese el número {i}: "))
        elementos.append(num)
    
    return elementos

def copiar(lista_copiar):
    copia = []
    for i in lista_copiar:
        copia.append(i)
    return copia

def ordenamiento_burbuja(lista_numeros):
    lista = copiar(lista_numeros)
    n=len(lista)
    for i in range(n):
        for j in range(n-1-i):
            if lista[j] > lista[j+1]:           #Podemos invertir el <
                aux = lista[j]
                lista[j] = lista[j+1]
                lista[j+1] = aux
    return lista[7:4:-1]                       #debemos poner lista[:3] ---> indica que toma desde el elemento 0 hasta el elemento 2 incluido con paso 1 lista[0:3:1]


print(ordenamiento_burbuja(crear()))
