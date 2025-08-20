# 10. Leer 4 precios. Calcular el total, el promedio y mostrar los precios ordenados por burbuja.
precios = []

def ingresar():
    for i in range(1,5):
        precio = float(input(f"Ingrese el precio {i}: "))
        precios.append(precio)
    return precios

def total(lista):
    return sum(lista)

def promedio(lista):
    return f"{sum(lista)/len(lista):.2f}"

def copiar(lista):
    copia = []
    for i in lista:
        copia.append(i)
    return copia

def ordenar(lista_ordenar):
    lista = copiar(lista_ordenar)
    n=len(lista)
    for i in range(n):
        for j in range(n-1-i):
            if lista[j] > lista[j+1]:
                aux = lista[j]
                lista[j] = lista[j+1]
                lista[j+1] = aux
    return lista

ingresar()
print("Total: ",total(precios))
print("Promedio: ",promedio(precios))
print("Lista ordenada: ",ordenar(precios))

    