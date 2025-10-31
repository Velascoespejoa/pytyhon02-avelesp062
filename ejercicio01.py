numeros = []
numerosReverso = []

for i in range(1,101):
    numeros.append(i)

for num in numeros:
    numerosReverso.append(numeros[-num])
    print(numeros[-num],end="," )
    
    