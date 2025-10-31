import random

tamano = input("Tamaño de listado de palabras: ")
palabras = []
tamano = int(tamano)
for num in range(1,tamano+1):
    palabras.append(input("Dame una palabra: "))
    
print("Listado de palabras: ")
for palabra in palabras:
    print(palabra)

mitad = int(tamano / 2)
palabras[mitad] = input("Nueva palabra: ")

print("Listado de palabras actualizado: ")
for palabra in palabras:
    print(palabra)
    
palabraBuscar =  input("palabra a buscar en la lista: ")
if palabraBuscar in palabras:
    print(f"¡{palabraBuscar} Está en la lista!")
else:
    print(f"{palabraBuscar} no está en la lista :(")
    
numaleatorio = random.randint(0,len(palabras) -1)
print(palabras[numaleatorio])