menu = """
Restaurante El Pollo Farsante
1.Papas Fritas
2.Cafe y tortas
3.Kumis
4.ALmohabana
5.Arepas con queso
6.Salir
"""
print(menu)
opcion = 0
cuenta = 0
suma = 0
t1 = 0
t2 = 0
t3 = 0
t4 = 0
t5 = 0
t6 = 0
while opcion !=6:
    print(menu)
    opcion = int(input("Ingrese una Opcion del menu:"))
    if opcion == 1:
        print("Papas fritas")
        cuenta += 500
        t1 +=500
    elif opcion == 2:
        print("cafe y torta")
        cuenta += 1000
        t2 +=1000
    elif opcion == 3:
        print("kumis")
        cuenta += 1500
        t3 +=1500
    elif opcion == 4:
        print("Almohabana")
        cuenta += 2000
        t4 +=2000
    elif opcion == 5:
        print("Arepas con Queso")
        cuenta += 2500
        t5 +=2500
    elif opcion == 6:
        print("hasta luego, esperamos nos visites luego.. y debe pagar: ",cuenta)
        print(f" Los valores por opcion 1= $ {t1}  y su cantidad {t1/500}")
        print(f" Los valores por opcion 2= $ {t2}  y su cantidad {t2/1000}")
        print(f" Los valores por opcion 3= $ {t3}  y su cantidad {t3/1500}")
        print(f" Los valores por opcion 4= $ {t4}  y su cantidad {t4/2000}")
        print("Los valores por opcion 5= $ ",f"{t5}", " y su cantidad ",f"{t5/2500:.2f}")
        
        break
    else:
        print("Opcion Incorrecta")
    
        
print("aqui continua el programa...")


      
            

                        
            

