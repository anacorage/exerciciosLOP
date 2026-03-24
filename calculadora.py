import math

n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

op = int(input("1+ 2- 3* 4/ 5^ 6√ 7par 8impar: "))

if op == 1:
    print(n1 + n2)
elif op == 2:
    print(n1 - n2)
elif op == 3:
    print(n1 * n2)
elif op == 4:
    print(n1 / n2)
elif op == 5:
    print(n1 ** n2)
elif op == 6:
    print(math.sqrt(n1))
elif op == 7:
    print("Par" if n1 % 2 == 0 else "Não é par")
elif op == 8:
    print("Ímpar" if n1 % 2 != 0 else "Não é ímpar")