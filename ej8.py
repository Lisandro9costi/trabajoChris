import os
os.system("cls")

num = float(input("Ingresa un numero: \n"))

signo = "Positivo"

if num > 0:
    signo = "Positivo"
elif num == 0:
    signo = "Cero"
else:
    signo = "Negativo"

print(f"Es un numero {signo} y es {"Par" if num % 2 == 0 else "Impar"}")