def soma_n(*n): # pode receber quantos dados forem, use '*' no inicio 
    soma = 0
    for num in n:
        soma += num
    return soma

if __name__ == '__main__':
    print(soma_n(10,5))