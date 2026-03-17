import os
os.system("cls")

num1 = float(input("Pon un numero: ")); num2 = float(input("Pon otro: "))

print("Elige una operacion\n  1)Suma\n  2)Resta\n  3)Multiplicacion\n  4)Division")
op = int(input("Operacion = "))

res = float()

if op == 1:
    res = num1 + num2
    print(res)
elif op == 2:
    res = num1 - num2
    print(res)
elif op == 3:
    res = num1 * num2
    print(res)
elif op == 4:
    if num2 == 0:
        print("Como vas a dividir entre 0 animal?")
    else:
        res = num1 / num2
        print(res)
else:
    print("Error")