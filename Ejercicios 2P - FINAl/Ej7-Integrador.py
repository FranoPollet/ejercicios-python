# 7. Mostrar un menú donde el usuario elige el método de ordenamiento. Luego ordenar una lista de 6 números y mostrar el resultado.
numeros = []

def menu():
    print("\n--- MÉTODOS DE ORDENAMIENTO ---")
    print("1. BURBUJA\n2. SELECCIÓN\n3. INSERCIÓN\n4. SALIR\n5. INGRESAR UNA LISTA NUEVA\n")

def opciones():
    while True:
        op = input("Ingresa tu opción (1|2|3|4|5): ")
        match op:
            case "1":
                print("\n1.BURBUJA")
                print("Lista orginal:", numeros)
                print(ordenamiento_burbuja(numeros))
                menu()
            case "2":
                print("\n2.SELECCIÓN")
                print("Lista orginal:", numeros)
                print(ordenamiento_seleccion(numeros))
                menu()
            case "3":
                print("\n3.INSERCIÓN")
                print("Lista orginal:", numeros)
                print(ordenamiento_insercion(numeros))
                menu()
            case "4":
                print("\nHasta la próxima")
                break
            case "5":
                print("\n5.INGRESAR UNA LISTA NUEVA")
                ingresar(numeros)
                print("Ingresaste la lista: ", numeros)
                menu()
            case _:
                print("\nOpción inválida!")
                menu()

def ingresar(lista):
    for i in range(1,7):
        num = float(input(f"Ingrese número {i}: "))
        lista.append(num)

def ordenamiento_burbuja(lista_numeros):
    lista = copiar(lista_numeros)
    n=len(lista)
    for i in range(n):
        for j in range(n-1-i):
            if lista[j] > lista[j+1]:
                aux = lista[j]
                lista[j] = lista[j+1]
                lista[j+1] = aux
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
    return lista

def copiar(lista_copiar):
    copia = []
    for i in lista_copiar:
        copia.append(i)
    return copia


menu()
opciones()

