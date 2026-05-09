# o generator ele gera sobre demanda
gererator = (i ** 2 for i in range(10) if i % 2 == 0)

for numero in gererator:
    print(numero)