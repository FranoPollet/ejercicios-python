# 11. Leer 5 palabras, mostrarlas ordenadas por inserción y luego pedir una palabra a buscar (mostrar si está o no).

palabras = []

def ingresar():
    for i in range(1,6):
        palabra = input(f"Ingresa la palabra {i}: ").lower()
        palabras.append(palabra)

def copiar(lista):
    copia = []
    for i in lista:
        copia.append(i)
    return copia

def ordenar_insercion(lista_palabras):
    lista = copiar(lista_palabras)
    n=len(lista)
    for i in range(1,n):
        valor = lista[i]
        j = i-1
        while j>=0 and lista[j] > valor:
            lista[j+1] = lista[j]
            j-=1
        lista[j+1] = valor
    return lista

def buscar(palabra_buscar, lista):
    for i in lista:
        return i==palabra_buscar
    
ingresar()
print("Lista ordenada: ", ordenar_insercion(palabras))
palabra = input("Ingrese la palabra que desa buscar en la lista: ").lower()
print(f"{palabra} en la lista? {buscar(palabra, palabras)} ")