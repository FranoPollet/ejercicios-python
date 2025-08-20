# Ejercicio 3 – Conteo de votos
#Simular una votación entre tres listas políticas:
#
#A: Lista Azul
#B: Lista Blanca
#C: Lista Celeste
#Ingresar 15 votos usando un menú implementado con match-case. Contar cuántos votos obtuvo cada lista y mostrar el resultado final.



def menu():
    print("--- VOTACIÓN POLÍTICA ---")
    print("Listas:\nA.Lista Azul\nB.Lista Blanca\nC.Lista Celeste\n")

def ingreso(num_voto):
    voto = input(f"Ingrese el voto {num_voto}: ").upper()
    while voto not in ["A","B","C"]:
        voto = input(f"Ingrese nuevamente el voto {num_voto}: ").upper()
    return voto

def contar_voto():
    azul=0
    blanca=0
    celeste=0
    for i in range(1,16):
        menu()
        voto = ingreso(i)
        match voto:
            case "A":
                azul+=1
            case "B":
                blanca+=1
            case "C":
                celeste+=1
    
    return azul, blanca, celeste
            
def resultados(azul, blanca, celeste):
    print(f"La Lista Azul obtuvo {a} votos")
    print(f"La Lista Blanca obtuvo {b} votos")
    print(f"La Lista Celeste obtuvo {c} votos")

a, b, c = contar_voto()
resultados(a, b, c)