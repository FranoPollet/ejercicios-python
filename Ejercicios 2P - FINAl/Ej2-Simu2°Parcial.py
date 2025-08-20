#Ejercicio 2 – Productos y ordenamiento por precio
#Crear un programa que permita ingresar productos con su precio hasta que se escriba "fin" como nombre.
#
#Luego:
#
#Mostrar el monto total acumulado.
#Ordenar y mostrar los productos de mayor a menor precio (usar ordenamiento manual, por ejemplo, burbuja).
#Utilizar un diccionario para guardar los productos (clave: nombre, valor: precio).

productos = {}

def ingreso():
    i = 1
    while True:
        producto  = input(f"Ingrese el nombre del producto {i} (escriba 'FIN' para finalizar): ").lower()
        if producto=="fin":
            print("Hasta la proxima!")
            break
        else:
            precio = float(input(f"Ingresa el precio del Producto {+i}: {producto} = $ "))
            while precio<0:
                print("Precio inválido\nVolvé a ingresar")
                precio = float(input(f"Ingresa el precio del Producto {+i}: {producto}: "))
        productos[producto]=precio
        i+=1

def total(diccionario):
    total = 0
    for valores in diccionario.values():
        total+=valores
    return total

def ordenar_precio(diccionario):
    
    return sorted(diccionario.items(), key=lambda item: item[1])

def opciones():
    print("Productos y precios")
    print("1.Ingresar\n2.Total\n3.Ordenar\n4.Mostrar\n5.Salir\n")
    while True:
        op = input("Ingresa tu opción (1|2|3|4|5):")
        match op:
            case "1":
                ingreso()
            case "2":
                print(total(productos))
            case "3":
                print(ordenar_precio(productos))
            case "4":
                print(productos)
            case "5":
                break
            case _:
                print("Opción inválida")

opciones()
