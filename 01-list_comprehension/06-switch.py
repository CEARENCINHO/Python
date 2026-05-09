# uma simulação do switch

def dias_da_semana(dia):
    dias = {
        (1,7): "Fim de semana",
        tuple(range(2,7)): 'Dia de semana'# o range já cria um indices de 2 até o 7
    }
    dia_escolhido = (tipo for numeros, tipo in dias.items() if dia in numeros)
    return next(dia_escolhido, "** dia invalido **")

if __name__ == '__main__':
    for dia in range(1,8):
        print(f'{dia}: {dias_da_semana(dia)}')

