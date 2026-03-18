#asi son los comentarios,primera manera, todo a la derecha del #, queda comentario
"""
con triple comilla, comentario
con multiples lineas de codigo
"""

# <defino_variable> = <valor>
# son de tipado dinamico, ya que las variables toman el tipo de dato del valor
# se recomienda nomenclatura <snake_case> todo en minusculas y separado por _ cuando sean mas de una palabra
name = "codigoF"  # str
print(name)
age = 10

# para conocer el tipo de dato de una variable,con  type
print(type(name))
print(type(age))

# tipos de datos

# Strings
first_name="c'o'dy"
last_name='facil"i"to'
print(first_name)
print(last_name)

#integers numeros enteros positivos o negativos
edad = 100_000_000  #podemos separar con guion bajo, el numero solo para cuestiones de visibilidad
# en el print lo obsevaremos sin el guin bajo
print(type(edad))
print(edad)

# floats numeros decimales con o sin signo
pi = 3.1416
print(pi)
print(type(pi))

#Booleans (Verdadero (True) / Falso (False))
is_active = True
print(is_active)
print(type(is_active))

# las constantes no existe en python, para simular la escribimos en mayusculas y 
# la tratamos de lectura, es decir que no cambiamos su valor y respetamos eso

COLEGIO = "San Jose de Tarbes"

# int
numero = 10
resultado = numero / 10  #  esta division el resulatado sera float

print(resultado)
print(type(resultado))  # float

resultado = numero // 10  #  esta division el resulatado sera int
print(type(resultado)) # int

# operadores relacionales
#compara numeros enteros o flotantes con resultado booleano: ==, <, >, !=

uno = 10
dos = 20
comparo = uno == dos
print(comparo)  # False
print(type(comparo)) # bool

comparo = uno < dos
print(comparo)  # True
print(type(comparo)) # bool

# operadores logicos: and   or   not
# con and para que sea el resultado sea true nuestras 2 comparaciones deben ser true

comparar = True and True and False
print(comparar) #False

comparar = True and True and True
print(comparar) #True

#or si al menos una comparacion es True, nos da True, de resto es False

comparar = True or False or False
print(comparar) #True

comparar =  False or False
print(comparar) #False

# not niega el valor booleano
