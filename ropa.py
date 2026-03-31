# variables

n_ropa = 0
n_detergente = 300
n_suavizante = 100

# Entrada 

n_ropa = int(input("ingrese numero de kilos (ropa) que debe lavar: "))

3 # Cálculo

kilos_detergente = n_detergente * n_ropa
kilos_suavizante = n_suavizante * n_ropa

print("Para lavar", n_ropa,"Kilos de ropa", "necesita", kilos_detergente,"de detergente", "y necesita", kilos_suavizante, "de suavizante")