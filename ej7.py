import os
os.system("cls")

nombre = input("Como te llamas? \n")
edad = int(input("Cuantos años tienes? \n"))
resi = input("Donde vivis? \n")

añon = 2026 - edad

os.system("cls")

print(f"hola {nombre} \n  -Año de nacimiento: {añon} \n  -Edad: {edad} \n  -Residencia: {resi} \n  -Mayor de edad?: {"Si" if edad >= 18 else "No"} \n  -Multiplo de 5?: {"Si" if edad % 5 == 0 else "No"}")

