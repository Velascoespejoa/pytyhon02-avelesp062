peso = float(input("Dime tu peso(Kg)"))
altura = float(input("Dime tu altura(Metros)"))

altura = altura * altura
imc = peso / altura

print(f"Tu Índice de masa corporal es: {imc:.1f}")