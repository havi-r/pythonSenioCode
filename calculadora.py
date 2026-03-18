nombre = input("como te llasmas: ")
n1 = int(input("Primer Numero: "))
n2 = int(input("Primer Numero: "))
print(f" Hola {nombre} las operaciones basicas  ")
print(f"suma {n1 + n2} ")
print(f"resta {n1 - n2} ")
print(f"Multiplicacion {n1 * n2} ")
print(f"Division Entera {n1 / n2:.1f} ")
print(f"La potencia {n1 ** n2} ")
print(f"Modulo {n1 % n2} ")

radio = float(input("valor del radio: "))
print(f" El radio {radio} su area del circulo  {3.1416 * (radio**2):.2f}") # 2 decimales

base = int(input(" La base del triangulo es: "))
altura = int(input("la altura del triangulo es: "))
print (f" la base {base} y la altura {altura} su area de triangulo rectagulo es {(base * altura)/2:.2f}")

# valor salario semanal de un trabajador
horast = float(input(" cuantas horas trabajas por dia: "))
valorh = int(input("Cuanto es el valor de la hora trabajada?: "))
print(f" Por dia trabajo {horast} horas, a la semana {horast * 7}, la hora vale {valorh}, por lo tanto el sueldo = {horast*7*valorh}") 


