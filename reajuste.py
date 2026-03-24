salario = float(input("Digite o salário: "))

if salario <= 1000:
    perc = 0.20
elif salario <= 1700:
    perc = 0.15
elif salario <= 2300:
    perc = 0.10
else:
    perc = 0.05

aumento = salario * perc
novo = salario + aumento

print(f"Salário: R$ {salario:.2f}")
print(f"Aumento: {perc*100:.0f}%")
print(f"Valor aumento: R$ {aumento:.2f}")
print(f"Novo salário: R$ {novo:.2f}")