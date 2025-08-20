# 5. Pedir 5 números y ordenarlos usando burbuja si el usuario elige la opción 1, selección si elige 2.

def copiar(lista):
    copia = []
    for i in lista:
        copia.append(i)
    return copia

def burbuja(lista_bbl):

    lista = copiar(lista_bbl)
    n = len(lista)

    for i in range(n):
        for j in range(n-1-i):
            if lista[j] > lista[j+1]:
                aux = lista[j]
                lista[j] = lista[j+1]
                lista[j+1] = aux
    
    return lista

def seleccion(lista_slc):
    
    lista = copiar(lista_slc)
    n = len(lista)

    for i in range(n):
        min_pos=i
        for j in range(i+1,n):
            if lista[j] < lista[min_pos]:
                min_pos=j
        aux = lista[i]
        lista[i] = lista[min_pos]
        lista[min_pos] = aux

    return lista

def ingreso():
    numeros = []
    for i in range(1,6):
        num = int(input(f"Ingresa el {i}° número: "))
        numeros.append(num)
    return numeros

def menu():
    print("\nElija su métdo de ordenamiento de la lista")
    print("MÉTODO\n1.BURBUJA\n2.SELECCIÓN\n3.SALIR\n4.INGRESAR LISTA\n5.BORRAR LISTA\n6.MOSTRAR LISTA\n")

def opciones():
    op4 = []
    while True:
        op = input("Ingresa tu opción (1|2|3|4|5|6): ")
        match op:
            case "1":
                print("Has elegido método:\n1.BURBUJA")
                if len(op4)>0:
                    nums = op4
                else:
                    nums = ingreso()
                print(f"Has ingresado la siguiente lista: {nums}")
                print("Por favor aguarde, estamos ordenando su lista...")
                print("Lista ordenada:", burbuja(nums))
                menu()
            
            case "2":
                print("Has elegido método:\n2.SELECCIÓN")
                if len(op4)>0:
                    nums = op4
                else:
                    nums = ingreso()
                print(f"Has ingresado la siguiente lista: {nums}")
                print("Por favor aguarde, estamos ordenando su lista...")
                print("Lista ordenada:", seleccion(nums))
                menu()

            case "3":
                print("3.SALIR\nHasta la próxima!")
                break

            case "4":
                print("4.INGRESAR")
                op4 = ingreso()
                menu()

            case "5":
                op4 = []
                print("Lista borrada con éxito")
                menu()

            case "6":
                if len(op4)>0:
                    print("\nSu lista ingresada es: ", op4)
                else:
                    print("\nNo ingreaste ninguna lista\nIngresa 4 para agregar una nueva")
                menu()


            case _:
                print("\nERROR\nIngreso inválido\nVolvé a ingresar")

menu()
opciones()