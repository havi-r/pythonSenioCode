# ciclo while mientras cumpla condicion
i = 1
tabla = int(input("la tabla del: "))
while i <= 10:
    print(i," * ",tabla, " = ",i*tabla)  #\saldo de linea \t  tabulador
    i += 1
print("fin del programa")

#match 
dia = input("Que dia seleccionas ara convertirlo entre 1 al 7: ")
match dia:
    case "1":
        print("seleccionaste Lunes")
    case "2":
        print("seleccionaste Martes")
    case "6":
        print("seleccionaste sabado")
    case "7":
        print("seleccionaste Domingo")
    case _:
        print("dia no existe")

    