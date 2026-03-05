line1 = input().split(" ")
line2 = input().split(" ")
cod1, qtde1, valor1 = line1
cod2, qtde2, valor2 = line2
total = (int(qtde1) * float(valor1)) + (int(qtde2) * float(valor2))
print(f'VALOR A PAGAR: R$ {total:.2f}')