valor = input().split(" ")

a, b, c = valor
pi = 3.14159

triangulo = (float(a) * float(c))/2
circulo = pi * (float(c)* float(c))
trapezio = float(c) *(float(a) + float(b)) / 2
quadrado = float(b) * float(b)
retangulo = float(a) * float(b)


print("TRIANGULO: %0.3fnCIRCULO: %0.3fnTRAPEZIO: %0.3fnQUADRADO: %0.3fnRETANGULO: %0.3f" % (triangulo, circulo, trapezio, quadrado, retangulo))