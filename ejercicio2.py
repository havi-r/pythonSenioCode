#pedir informacion al usuario por teclado, input() la cual permite capturar todo lo que el usuario
# digite hasta que de enter

message = input("ingresa tu nombre: ")  # str
print("tu nombre es: ", message)

# para que el input arroje un entero, un float lo transformamos asi
full_name = input("Tu nombre es: ") # str
age = int(input("tu edad es: ")) >= 18  # int
height = float(input("tu altura es: "))  #float
status = input("tu usuario se encuentra activo(yes/no)? ") == "yes" #bool
print(full_name)
print(age)
print(height)
print(status)
print(type(full_name))
print(type(age))
print(status)
print(type(status))

