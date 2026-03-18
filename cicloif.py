sueldo = int(input("Sueldo: "))
if sueldo < 2000000:
    sueldo+=150000
    
else:
    print("No cumple la condicion")    
print(f"El sueldo es {sueldo}")

edad = int(input("Tu edad es: "))
if edad > 17:
    print("eses mayor de edad con {edad} años")
else:
    print("eres menor de edad")
    
#dias de la semana con if

dia = int(input("Dia de la semana: "))

if dia == 1:
    print(f"El dia {dia} = lunes")
if dia == 2:
    print(f"El dia {dia} = martes")
if dia == 3:
    print(f"El dia {dia} = miercoles")
else:
    print(f"El dia {dia} No esta entre lunes a miercoles")
            
# usando match
respuesta = input("Tu respuesta es: ")
match respuesta:
    case "Si":
        print(f"Es valido {respuesta}")
    case "No":
        print(f" Es valido la rta {respuesta}")
    case _:
        print("la repuesta", respuesta, "No es valida")
   
   
animal = input("Que animal tiens en casa:? ")
match animal:
    case "perro":
        print("es un perro")
    case "gato":
        print("es un gato")
    case _:
        print("no tenemos esos animaes")
            
        
            
             
                   
            