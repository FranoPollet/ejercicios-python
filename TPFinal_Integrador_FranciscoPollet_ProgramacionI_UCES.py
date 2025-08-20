#Programa desarrollado por:
#--> FRANCISCO POLLET 

###########################################################################################################

#Sistema de gestión de asistencias e inasistencias de alumnos para utilizar en el aula de manera práctica.
#Permitiendo al docente registrar, consultar y analizar las asistencias de cada estudiante durante un 
#período de días hábiles.

#El sistema permite:

#✅ Tomar asistencia a cada alumno por día, registrando como 'Presente' o 'Ausente'
#✅ Mostrar listados de asistencias en inasistencias de todos los alumnos
#✅ Calcular totales de asistencia e inasistencias, tanto generales como por género
#✅ Calcular el 'Porcentaje de asistencia' y la 'Asistencia media' durante los días registrados
#✅ Ordenar y mostrar listados por orden alfabético o por mayor cantidad de asistencias. 
#✅ Agregar o quitar alumnos de las listas de varones o mujeres según se requiera.
#✅ Modificar las asistencias de un alumno en caso de error de carga.
#✅ Resetear las asistencias para comenzar un nuevo período. 
#✅ Ofrecer una interfaz de menú clara, limpia y sencilla para el docente, operable desde la terminal

#De esta forma se ofrece una solución a un problema de la vida real. Facilitando al docente la organización,
#el seguimiento y el análisis de las asistencias de sus alumnos de manera ordenada y eficiente, con la
#posibilidad de obtener reportes útiles para el control de la asistencia durante un ciclo lectivo o un
#período determinado (Diario, Semanal, Quincenal, Mensual, etc...)

#Personalmente del programa espero poder implementar más bibliotecas u otros sistemas para que se utilice
#cotidianamente para la toma de asistencia, logrando almacenar datos sin perderlos en el tiempo. Logrando
#también tener una interfaz más sencilla y accesible mediante alguna página web o App.
#Es decir, que el docente pueda tomar lista un día a cada alumno, y volver al día siguiente a realizar
#lo mismo, y que al final del mes pueda ver los resultados necesarios.

###########################################################################################################


import os

chicos = {"Pollet Francisco": [0,0], "Garcia Lautaro":[0,0], "Parra Santiago":[0,0], "Pavone Lucas":[0,0], "Mulhall Juan Pablo":[0,0], "Silva Juan Manuel":[0,0]}

chicas = {"Bambace Carolina": [0,0], "Pollet Constanza": [0,0], "Silva Juliana": [0,0], "Garro Morena": [0,0], "Contardi Lucila": [0,0], "Martin Lucila": [0,0]}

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

def total_in_asistencia(dic1, dic2, tipo):              #Retorna total asistencia o inasistencia
    limpiar()
    total = 0
    for valores in dic1.values():
        total += valores[tipo]
    for j in dic2.values():
        total += j[tipo]
    return total

def in_asistencia_genero(dic, tipo):                    #Retorna total de asistencia o inasistencia pasandole la lista de genero
    limpiar()
    total = 0
    for valores in dic.values():
        total += valores[tipo]
    return total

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

    print(f"\n{'N°':<3} {'APELLIDO y NOMBRE':<25} {'ASISTENCIAS'}")
    print("￣"*22)
    k=1
    for i in range(n):
        print(f"{str(k)+')':<3} {nombres[i]:<29}  {asistencia[i][0]}\n{'￣'*22}")
        k+=1

def quitar(dic):                                        #Printea Damos al usuario la posibilidad de eliminar una persona del diccionario
    limpiar()
    while True:
        eliminar = input("\nIngrese apellido y nombre de la persona que desea quitar de la lista (0 para salir):\n--> ")
        match eliminar.lower():
            case "0":
                print("\nsalir\n")
                break
            case _:
                encontrado = False
                for clave in dic.keys():
                    if clave == eliminar:
                        encontrado = True
                if not encontrado:
                    print("No existe la persona ingresada")
                else:
                    del dic[eliminar]
                    print(f"\nHas eliminado a {eliminar}")
                    print(f"\nAsí quedo tu lista de alumnos:\n")
                    print(f"{'APELLIDO Y NOMBRE'}")
                    print("￣"*10)
                    for clave in dic.keys():
                        print(f"{clave}\n{'￣'*10}")  

def agregar(dic):                                       #Printea Damos al usuario la posibilidad de agregar una persona al diccionario
    limpiar()
    while True:
            agrega = input("\nIngrese apellido y nombre de la persona que desea agregar a la lista (0 para salir):\n--> ")
            match agrega:
                case "0":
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
                        print(f"\nHas agregado a {agrega}")
                        print(f"\nAsí quedo tu lista de alumnos:\n")
                        print(f"{'APELLIDO Y NOMBRE'}")
                        print("￣"*10)
                        for clave in dic.keys():
                            print(f"{clave}\n{'￣'*10}")
                    
def mostrar_asistencias(dic):                           #Printea un cuadro de la lista de asistencias e inasistencias
    print(f"\n{'APELLIDO y NOMBRE':<35} {'ASISTENCIAS':<15}  {'INASISTENCIAS':<15}") 
    print("￣"*35)
    for clave, valor in dic.items():
        print(f"{clave.upper():<40} {valor[0]:<16} {valor[1]}\n{'￣'*35}")   #{valor:[alineación][ancho][.decimales][tipo]}

def porcentaje_asistencia(dic1, dic2):                  #Retorna el porcentaje de asistencia 
    limpiar()
    asistencia = total_in_asistencia(dic1, dic2, 0)
    inasistencia = total_in_asistencia(dic1, dic2, 1)
    return (f"{((asistencia*100) / (asistencia+inasistencia)):.1f}") 

def asistencia_media(dic1, dic2, dias):                 #Retorna la asistencia media
    limpiar()
    asistencia = total_in_asistencia(dic1, dic2, 0)
    return (f"{(asistencia / (dias-1)):.1f}")

def buscar_mostrar(dic1, dic2):                         #Printea | Damos al usuario la posibilidad de buscar cierta persona en los diccionarios pasados como parametros
    limpiar()
    while True:
        encontrado=False
        nombre = input("Ingrese el apellido y nombre de la persona que desea bucar (0 para salir):\n--> ")
        if nombre=="0":
            break
        else:
            for nombres, asistencias in list(dic1.items()) + list(dic2.items()):
                if nombres.lower()==nombre.lower():
                    print(f"\n{'APELLIDO y NOMBRE':<35} {'ASISTENCIAS':<15}  {'INASISTENCIAS':<15}") 
                    print("￣"*35)
                    print(f"{nombres:<40} {asistencias[0]:<16} {asistencias[1]}\n{'￣'*35}")
                    encontrado=True
            if not encontrado:
                print("Nombre no encotrado")

def modificar(dic):                                     #Modificar asistencias
    limpiar()
    while True:
        modfy=False
        print("Ingrese el apellido y nombre de la persona que desea modificar sus asistencias")
        nom = input("Apellido y nombre (0 para volver al menu)\n-->")
        if nom=="0":
            break
        for nombre, asistencias in dic.items():
            if nombre.lower()==nom.lower():
                dic[nombre]=[0,0]
                for i in range(1,DIA):
                    print(f"Día {i}")
                    print(nombre)
                    while True:
                        asist = input("P | A : ").upper()
                        match asist:
                            case "A":
                                dic[nombre][1]+=1
                                break
                            case "P":
                                dic[nombre][0]+=1
                                break
                            case _:
                                print("\nIngresa nuevamente")
                print("\n¡Modificación exitosa!\n")
                modfy = True
                
        if not modfy:
            print("\nAlumno no encontrado\nVuelva a ingresar\n")

def resetear(dic):                                      #Resetear asistencias a 0
    for clave, valor in dic.items():
        dic[clave]=[0,0]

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
    print("16. Modificar asistencias (Varones)")
    print("17. Modificar asistencias (Mujeres)")
    print("18. Resetear asistencias")
    print(" 0. Salir")
    print("="*55)


limpiar()
DIA = int(input("Ingresa la cantidad de días a tomar asistencia (Hábiles): "))+1
def main(chicos, chicas, DIA):          #Función principal
    limpiar()
    asistencia = False
    while True:
        menu()
        print("Ingrese un número del 1 al 15 (0 para salir)")
        op = input("Ingrese su opción: ")
        match op:
            case "1":       #Tomar Asistencia
                print("1. Tomar asistencia")
                tomar_asistencia(chicos)
                tomar_asistencia(chicas)
                asistencia = True
            case "2":       #Mostrar asistencias e inasistencias
                limpiar()
                print("2. Mostras asistencia e inasistencia")
                mostrar_asistencias(chicos)
                mostrar_asistencias(chicas)
                input("\n[ENTER] para regresar")
            case "3":       #Total de asistencias
                print("3. Total de asistencias")
                print(f"El total de asistencias fue de: {total_in_asistencia(chicos, chicas, 0)}")
                input("\n[ENTER] para regresar")
            case "4":       #Total de inasistencias
                print("4. Total de inasistencias")
                print(f"El total de inasistencias fue de: {total_in_asistencia(chicos, chicas, 1)}")
                input("\n[ENTER] para regresar")
            case "5":       #Total de asistencias (Varones)
                print("5. Total de asistencias (Varones)")
                print(f"El total de asistencia de los varones es de: {in_asistencia_genero(chicos, 0)} ")
                input("\n[ENTER] para regresar")
            case "6":       #Total de inasistencias (Varones)
                print("6. Total de inasistencias (Varones)")
                print(f"El total de inasistencias de los varones es de: {in_asistencia_genero(chicos, 1)}")
                input("\n[ENTER] para regresar")
            case "7":       #Total de asistencias (Mujeres)
                print("7. Total de asistencias (Mujeres)")
                print(f"El total de asistencias de las mujeres es de: {in_asistencia_genero(chicas, 0)}")
                input("\n[ENTER] para regresar")
            case "8":       #Total de inasistencias (Mujeres)
                print("Total de inasistencias (Mujeres)")
                print(f"El total de inasistencias de las mujeres es de: {in_asistencia_genero(chicas, 1)}")
                input("\n[ENTER] para regresar")
            case "9":       #Buscar alumno/a
                print("9. Buscar alumno/a")
                buscar_mostrar(chicos, chicas)
            case "10":      #Porcentaje de asistencia
                limpiar()
                print("10. Porcentaje de asistencia")         
                if not asistencia:
                    print("\nNo has tomado asistencia aún\nNo es posible realizar el porcentaje\nIngrese opción [1] Tomar Asistencia\n")
                else:
                    print(f'Porcentaje de asistencias = {porcentaje_asistencia(chicos, chicas)}%')
                input("\n[ENTER] para regresar")
            case "11":      #Asistencia media
                print("11. Asistencia media")
                print(f"La asistencia media es = {asistencia_media(chicos, chicas, DIA)}")
                input("\n[ENTER] para regresar")
            case "12":      #Ordenar de mayor a menor asistencia
                limpiar()
                print("12. Ordenar de mayor a menor asistencia")
                ordenar_asistencia(chicos)
                ordenar_asistencia(chicas)
                input("\n[ENTER] para regresar")
            case "13":      #Ordenar alfabéticamente
                limpiar()
                print("13. Ordenar alfabéticamente")
                ordenar_nombres(chicos)
                ordenar_nombres(chicas)
                input("\n[ENTER] para regresar")
            case "14":      #Agregar un nuevo alumno/a
                limpiar()
                print("14. Agregar un nuevo alumno/a")
                while True:
                    print("\nIngrese [1] para agregar un Varón, [2] para agregar una Mujer, [0] para salir")
                    genero = input("Ingrese 1 | 2 | 0:\n--> ")
                    if genero=="1":
                        agregar(chicos)
                    elif genero=="2":
                        agregar(chicas)
                    elif genero=="0":
                        print("\nSaliendo\n")
                        break
                    else:
                        print("\nERROR\nIngresa Nuevamente")
            case "15":      #Quitar un alumno/a
                limpiar()
                print("15. Quitar un alumno/a")
                while True:
                    print("\nIngrese [1] para quitar un Varón, [2] para quitar una Mujer, [0] para salir")
                    genero = input("Ingrese 1 | 2 | 0: ")
                    if genero=="1":
                        quitar(chicos)
                    elif genero=="2":
                        quitar(chicas)
                    elif genero=="0":
                        print("\nSaliendo\n")
                        break
                    else:
                        print("\nERROR\nIngresa Nuevamente")
            case "16":      #Modificar asistencias Varones
                print("[16] Modificar asistencias (Varones)")
                modificar(chicos)
            case "17":      #Modificar asistencias Mujeres
                print("[17] Modificar asistencias (Mujeres)")
                modificar(chicas)
            case "18":      #Resetear asistencias
                limpiar()
                resetear(chicos)
                resetear(chicas)
                print("Resetado con éxito")
                input("\n[ENTER] para regresar")
            case "0":
                limpiar()
                print("\nHasta la próxima!\n")
                break
            case _:
                limpiar()
                print("\nOpción NO válida\nVolvé a ingresar\n")
                input("\n[ENTER] para regresar")

main(chicos, chicas, DIA)