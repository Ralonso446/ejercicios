# Var

estatura = 0
peso = 0
imc = 0

# Entrada

estatura = float(input("Ingrese su estatura actuál: "))
peso = float(input("Ingrese su peso actuál: "))

# Cálculo

resultado_peso_alt = (peso / estatura**2)

print("Su IMC es de: ", resultado_peso_alt)