import random

sibolos = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"


longitud = int(input("que tan largo quieres que sea la contraseña?"))

resultado = ""

for i in range(longitud):

    caracter_random = random.choice(sibolos)


    resultado = resultado + caracter_random



print("tu contraseña es:", resultado)
