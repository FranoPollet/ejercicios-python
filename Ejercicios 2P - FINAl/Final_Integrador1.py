### Tomar asistencia todos los días
### Separados por genero
# Al finalizar mes contar cuantos días hábiles hubo
## De los chicos el total de alumnos presentes
## E inasistencias totales de los chicos
## De los chicas el total de alumnos presentes
## E inasistencias totales de las chicas
### Asistencias totales de chicas y chicos
### Inasistencias totales chicas y chicos
# El proceso es por sala A y sala B por separado
# Porcentaje = (Asistencia total *100 / (Asistencia total + Inasistencia total))
# resultado  = Asistencia total / inasistencia total (A confirmar)
# registrados por apellido en orden alfabetico
# Decir cuantos dias falto y estuvo presente cada uno
# que podamos quitar o agreagar un alumno a la lista eligiendo antes su genero
import os
DIA= 4 #int(input("Ingresa la cantidad de días a tomar asistencia (Hábiles): "))+1
chicos = {"Pollet Francisco": [0,0], "Garcia Lautaro":[0,0], "Parra Santiago":[0,0], "Pavone Lucas":[0,0], "Mulhall Juan Pablo":[0,0], "Silva Juan Manuel":[0,0]}

chicas = {"Bambace Carolina": [0,0], "Pollet Constanza": [0,0], "Silva Juliana": [0,0], "Garro Morena": [0,0], "Contardi Lucila": [0,0], "Martin Lucila": [0,0]}

def es_feriado(dia):
    while True:
        feriado = input(f"\nEl día {dia} fue feriado? Ingrese S para sí, N para no: ").lower()
        if feriado == "s":
            return True
            break
        elif feriado == "n":
            return False
            break
        else:
            print("\nIngresa nuevamente\n")

def asistencia_alumnos_semanal(dic, dic2):
    for i in range(1,DIA):
        print(f"Día {i}")
        if not es_feriado(i):
            tomar_asistencia(dic)
            tomar_asistencia(dic2)

def limpiar():                                          #Limpiamos la terminal
    os.system("cls" if os.name == "nt" else "clear")

def tomar_asistencia(dic):                              #Tomamos asistencia a cada persona por día hábil 
    limpiar()
    for clave in dic.keys():
        limpiar()
        print("Ingrese P (Presente) | A (Ausente) : ")
        for i in range(1,DIA):
            print(f"Día {i}")
            print(clave)
            while True:
                asist = input("P | A : ").upper()
                match asist:
                    case "A":
                        dic[clave][1]+=1
                        break
                    case "P":
                        dic[clave][0]+=1
                        break
                    case _:
                        print("\nIngresa nuevamente")

##########################################
def total_in_asistencia(dic1, dic2, tipo):              #Retorna total asistencia o inasistencia
    limpiar()
    total = 0
    for valores in dic1.values():
        total += valores[tipo]
    for j in dic2.values():
        total += j[tipo]
    return total

def asistencia_total(dic, dic2):
    total_asistencia = 0
    for valores in dic.values():
        total_asistencia += valores[0]
    for j in dic2.values():
        total_asistencia += j[0]
    return total_asistencia

def inasistencia_total(dic1, dic2):
    total_inasistencia = 0
    for valores in dic1.values():
        total_inasistencia += valores[1]
    for j in dic2.values():
        total_inasistencia += j[1]
    return total_inasistencia
##########################################

##########################################
def in_asistencia_genero(dic, tipo):                    #Retorna total de asistencia o inasistencia pasandole la lista de genero
    limpiar()
    total = 0
    for valores in dic.values():
        total += valores[tipo]
    return total

def asistencia_genero(dic):
    asistencia = 0
    for valores in dic.values():
        asistencia += valores[0]
    return asistencia

def inasistencia_genero(dic):
    inasistencia = 0
    for valores in dic.values():
        inasistencia += valores[1]
    return inasistencia
##########################################

def ordenar_asistencia(dic):                            #Printea un cuadro del diccionario ordenado por asistencia
    #limpiar()
    nombres = list(dic.keys())
    asistencia = list(dic.values())
    n = len(asistencia)
    for i in range(n):
        for j in range(n-1-i):
            if asistencia[j][0] < asistencia[j+1][0]:
                asistencia[j], asistencia[j+1] = asistencia[j+1], asistencia[j]
                nombres[j], nombres[j+1] = nombres[j+1], nombres[j]

    print(f"\n{'N°':<3} {'APELLIDO y NOMBRE':<25} {'ASISTENCIAS'}")
    print("￣"*22)
    k=1
    for i in range(n):
        print(f"{str(k)+')':<3} {nombres[i]:<29}  {asistencia[i][0]}\n{'￣'*22}")
        k+=1
    

def ordenar_nombres(dic):                               #Printea un cuadro de los nombres ordenados alfabeticamente y sus asistencias e inasistencias correspondientes
    nombres = list(dic.keys())
    asistencia = list(dic.values())
    n = len(nombres)
    for i in range(n):
        for j in range(n-1-i):
            if nombres[j] > nombres[j+1]:
                asistencia[j], asistencia[j+1] = asistencia[j+1], asistencia[j]
                nombres[j], nombres[j+1] = nombres[j+1], nombres[j]

    for i in range(n):
        print(nombres[i], ":", asistencia[i])

def quitar(dic):                                        #Printea Damos al usuario la posibilidad de eliminar una persona del diccionario
    limpiar()
    while True:
        eliminar = input("Ingrese apellido y nombre de la persona que desea quitar de la lista (S para salir): ")
        match eliminar.lower():
            case "s":
                print("\nsalir\n")
                break
            case _:
                encontrado = False
                for clave in dic.keys():
                    if clave.lower() == eliminar.lower():
                        encontrado = True
                if not encontrado:
                    print("No existe la persona ingresada")
                else:
                    del dic[eliminar]
                    print(f"Has eliminado a {eliminar}")
                    print(f"Así quedo tu lista: {dic}")      

def agregar(dic):                                       #Printea Damos al usuario la posibilidad de agregar una persona al diccionario
    limpiar()
    while True:
            agrega = input("Ingrese apellido y nombre de la persona que desea agregar a la lista (S para salir): ")
            match agrega.lower():
                case "s":
                    print("\nSalir\n")
                    break
                case _:
                    agregado = False
                    for clave in dic.keys():
                        if clave.lower() == agrega.lower():
                            agregado = True
                    if agregado:
                        print("La persona ingresada ya existe en la lista")
                    else:
                        dic[agrega] = [0,0]
                        print(f"Has agregado a {agrega}")
                        print(f"Así quedó tu lista: {dic}")
                    
def mostrar_asistencias(dic):                           #Printea un cuadro de la lista de asistencias e inasistencias
    print(f"\n{'APELLIDO y NOMBRE':<35} {'ASISTENCIAS':<15}  {'INASISTENCIAS':<15}") 
    print("￣"*35)
    for clave, valor in dic.items():
        print(f"{clave.upper():<40} {valor[0]:<16} {valor[1]}\n{'￣'*35}")   #{valor:[alineación][ancho][.decimales][tipo]}

def porcentaje_asistencia(dic1, dic2):                  #Retorna el porcentaje de asistencia 
    limpiar()
    asistencia = asistencia_total(dic1, dic2)
    inasistencia = inasistencia_total(dic1, dic2)
    return (f"{((asistencia*100) / (asistencia+inasistencia)):.1f}") 

def asistencia_media(dic1, dic2, dias):                 #Retorna la asistencia media
    limpiar()
    asistencia = asistencia_total(dic1, dic2)
    return (f"{(asistencia / (dias-1)):.1f}")

def buscar_mostrar(dic1, dic2):                         #Printea | Damos al usuario la posibilidad de buscar cierta persona en los diccionarios pasados como parametros
    limpiar()
    while True:
        encontrado=False
        nombre = input("Ingrese el apellido y nombre de la persona que desea bucar (S para salir): ")
        if nombre.lower()=="s":
            break
        else:
            for nombres, asistencias in list(dic1.items()) + list(dic2.items()):
                if nombres.lower()==nombre.lower():
                    print(f"{nombres} : {asistencias}")
                    encontrado=True
            if not encontrado:
                print("Nombre no encotrado")
      
def menu():                                             #Printea el menu
    limpiar()
    print("\n" + "="*55)
    print(f"{'PLANILLA DE ASISTENCIAS E INASISTENCIAS':^55}")
    print("="*55)
    print(f"{'OPCIONES':^55}")
    print("-"*55)
    print(" 1. Tomar asistencia general")
    print(" 2. Mostrar asistencias e inasistencias ")
    print(" 3. Total de asistencias")
    print(" 4. Total de inasistencias")
    print(" 5. Total de asistencias (Varones)")
    print(" 6. Total de inasistencias (Varones) ")
    print(" 7. Total de asistencias (Mujeres)")
    print(" 8. Total de inasistencias (Mujeres)")
    print(" 9. Buscar alumno/a")
    print("10. Porcentaje de asistencia")
    print("11. Asistencia media")
    print("12. Ordenar de mayor a menor asistencia")
    print("13. Ordenar alfabéticamente")
    print("14. Agregar un nuevo alumno/a")
    print("15. Quitar un alumno/a")
    print(" 0. Salir")
    print("="*55)
    
def main(chicos, chicas, DIA):
    limpiar()
    while True:
        menu()
        print("Ingrese un número del 1 al 15 (0 para salir)")
        op = input("Ingrese su opción: ")
        match op:
            case "1":
                print("1. Tomar asistencia")
                tomar_asistencia(chicos)
                tomar_asistencia(chicas)
            case "2":
                limpiar()
                print("2. Mostras asistencia e inasistencia")
                mostrar_asistencias(chicos)
                mostrar_asistencias(chicas)
                input("\n[ENTER] para regresar")
            case "3":
                print("3. Total de asistencias")
                print(f"El total de asistencias fue de: {total_in_asistencia(chicos, chicas, 0)}")
                input("\n[ENTER] para regresar")
            case "4":
                print("4. Total de inasistencias")
                print(f"El total de inasistencias fue de: {total_in_asistencia(chicos, chicas, 1)}")
                input("\n[ENTER] para regresar")
            case "5":
                print("5. Total de asistencias (Varones)")
                print(f"El total de asistencia de los varones es de: {in_asistencia_genero(chicos, 0)} ")
                input("\n[ENTER] para regresar")
            case "6":
                print("6. Total de inasistencias (Varones)")
                print(f"El total de inasistencias de los varones es de: {in_asistencia_genero(chicos, 1)}")
                input("\n[ENTER] para regresar")
            case "7":
                print("7. Total de asistencias (Mujeres)")
                print(f"El total de asistencias de las mujeres es de: {in_asistencia_genero(chicas, 0)}")
                input("\n[ENTER] para regresar")
            case "8":
                print("Total de inasistencias (Mujeres)")
                print(f"El total de inasistencias de las mujeres es de: {in_asistencia_genero(chicas, 1)}")
                input("\n[ENTER] para regresar")
            case "9":
                print("9. Buscar alumno/a")
                buscar_mostrar(chicos, chicas)
            case "10":
                print("10. Porcentaje de asistencia")
                print(f'Porcentaje de asistencias = {porcentaje_asistencia(chicos, chicas)}%')
                input("\n[ENTER] para regresar")
            case "11":
                print("11. Asistencia media")
                print(f"La asistencia media es = {asistencia_media(chicos, chicas, DIA)}")
                input("\n[ENTER] para regresar")
            case "12":
                limpiar()
                print("12. Ordenar de mayor a menor asistencia")
                ordenar_asistencia(chicos)
                ordenar_asistencia(chicas)
                input("\n[ENTER] para regresar")
            case "13":
                limpiar()
                print("13. Ordenar alfabéticamente")
                ordenar_nombres(chicos)
                ordenar_nombres(chicas)
                input("\n[ENTER] para regresar")
            case "14":
                print("14. Agregar un nuevo alumno/a")
                while True:
                    print("Ingrese 1 para agregar un Varón, 2 para agregar una Mujer, 0 para salir")
                    genero = input("Ingrese 1 | 2 | 3: ")
                    if genero=="1":
                        agregar(chicos)
                    elif genero=="2":
                        agregar(chicas)
                    elif genero=="0":
                        print("\nSaliendo\n")
                        break
                    else:
                        print("ERROR\nIngresa Nuevamente")
            case "15":
                print("15. Quitar un alumno/a")
                while True:
                    print("Ingrese 1 para quitar un Varón, 2 para quitar una Mujer, 0 para salir")
                    genero = input("Ingrese 1 | 2 | 3: ")
                    if genero=="1":
                        quitar(chicos)
                    elif genero=="2":
                        quitar(chicas)
                    elif genero=="0":
                        print("\nSaliendo\n")
                        break
                    else:
                        print("ERROR\nIngresa Nuevamente")
            case "0":
                limpiar()
                print("\nHasta la próxima!\n")
                break
            case _:
                print("\nOpción NO válida\nVolvé a ingresar\n")


main(chicos, chicas, DIA)

