# Variables

nota1 = 0
nota2 = 0
nota3 = 0

print("Ejemplo de notas a ingresar (7.0)") # <--- Mensaje en pantalla

# Entrada
nota1 = float(input("Ingrese la nota del primer alumno: "))
nota2 = float(input("Ingrese la nota del segundo alumno: "))
nota3 = float(input("ingrese la nota del tercer alumno: "))

# Cálculo

promedio_fin = (nota1 + nota2 + nota3) / 3

print("El promedio total entre los 3 alumnos es de: ", promedio_fin)