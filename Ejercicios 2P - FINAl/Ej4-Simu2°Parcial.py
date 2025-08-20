# Ejercicio 4 – Frecuencia de palabras
# Pedir al usuario que ingrese 3 frases. Por cada frase:
# 
# Separar las palabras.
# Contar cuántas veces aparece cada palabra entre todas las frases.
# Mostrar el listado de palabras y su frecuencia.
# No es necesario ordenar. Usar un diccionario y recorrer con for.

frecuencia={}

def ingresar_frases():
    frases_ingresadas = []
    for i in range(1,4):
        frase = input(f"Ingresa la frase {i}: ")
        frases_ingresadas.append(frase)
    return frases_ingresadas


def contar():
    frases = ingresar_frases()
    for frase in frases:
        palabras = frase.split()

        for palabra in palabras:
            if palabra in frecuencia:
                frecuencia[palabra]+=1
            else:
                frecuencia[palabra]=1


contar()
print(frecuencia)