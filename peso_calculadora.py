# Variables

peso = 0
peso_a_bajar = 0
minutos = 30
abdominales = 100

# Entrada

peso = int(input("Ingrese su peso actuál: "))
peso_a_bajar = int(input("Ingrese cuánto es lo que desea bajar: "))

# Cálculo 

minutos_a_trotar = peso * peso_a_bajar * minutos 
abdominales_necesarios = abdominales * peso

# Salida 

print("Usted debe trotar", minutos_a_trotar, "minutos al día", "y necesita hacer", abdominales_necesarios, "abdominales necesarios")