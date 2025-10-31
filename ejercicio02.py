import random

numVeces = random.randint(1,20)
numeros = []
for num in range(1,numVeces+1):
    numeros.append(random.randint(1,100))

print(f"el array contiene {len(numeros)} elementos ")
for num in numeros:
    print(num)