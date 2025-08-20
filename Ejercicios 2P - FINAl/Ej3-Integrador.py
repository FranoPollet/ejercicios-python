#3. Ingresar 6 edades. Usar selección para ordenarlas de menor a mayor.

edades = []

def ingreso():
    for i in range(1,7):
        edad = int(input(f"Ingresa la {i}° edad: "))
        while edad<0 or edad>150:
            print("Ingresaste una edad inválida\nPor favor volvé a ingresar\n")
            edad = int(input(f"Ingresa la {i}° edad: "))
        edades.append(edad)
    


def ordenar(lista):
    lista_ordenada = []
    for k in lista:
        lista_ordenada.append(k)

    n = len(lista_ordenada)

    for i in range(n):
        min_pos=i
        for j in range(i+1,n):
            if lista_ordenada[j] < lista_ordenada[min_pos]:
                min_pos=j
        aux = lista_ordenada[i]
        lista_ordenada[i] = lista_ordenada[min_pos]
        lista_ordenada[min_pos] = aux

    return lista_ordenada


ingreso()
print(edades)
print(ordenar(edades))



    
    