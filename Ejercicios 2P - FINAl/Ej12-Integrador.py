# 12. Cargar 6 números. Ordenarlos usando el método elegido por el usuario y mostrar el resultado paso a paso.

numeros = []

def ingreso():
    for i in range(1,7):
        num = int(input(f"Ingrse núemero {i}: "))
        numeros.append(num)

def ordenamiento_burbuja(lista_numeros):
    lista = copiar(lista_numeros)
    n=len(lista)
    for i in range(n):
        for j in range(n-1-i):
            if lista[j] > lista[j+1]:
                aux = lista[j]
                lista[j] = lista[j+1]
                lista[j+1] = aux
                print("Así va quedando tu lista: ",lista)
    return lista

def ordenamiento_seleccion(lista_numeros):
    lista = copiar(lista_numeros)
    n=len(lista)
    for i in range(n):
        min_pos=i
        for j in range(i+1,n):
            if lista[j] < lista[min_pos]:
                min_pos=j
        aux = lista[i]
        lista[i] = lista[min_pos]
        lista[min_pos] = aux
        print("Así va quedando tu lista: ",lista)
    return lista

def ordenamiento_insercion(lista_numeros):
    lista = copiar(lista_numeros)
    n=len(lista)
    for i in range(1,n):
        valor = lista[i]
        j = i-1
        while j>=0 and lista[j] > valor:
            lista[j+1] = lista[j]
            j-=1
        lista[j+1] = valor
        print("Así va quedando tu lista: ",lista)
    return lista

def copiar(lista_copiar):
    copia = []
    for i in lista_copiar:
        copia.append(i)
    return copia

def metodos():
    while True:
        op = input("Elegí tu método de ordenamiento:\n1.BURBUJA\n2.SELECCIÓN\n3.INSERCIÓN\n")
        match op:
            case "1":
                print("1.BURBUJA")
                print(ordenamiento_burbuja(numeros))
                break
            case "2":
                print("2.SELECCIÓN")
                print(ordenamiento_seleccion(numeros))
                break
            case "3":
                print("3.INSERCIÓN")
                print(ordenamiento_insercion(numeros))
                break
            case _:
                print("Opción NO válida\nVolvé a ingresar")

ingreso()
metodos()
