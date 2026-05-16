class Data:# definio o tipo Dat
    def __str__(self): # todo metodo tem que ter o parametro 'self'
        # usando o '__str__' não precisa chamar o metodo
        return f'{self.dia}/{self.mes}/{self.ano}'


d1 = Data() # criou um objeto
# voce consegue definir atributos da class mesmo não tendo definido nada na class
d1.dia = 5
d1.mes = 12
d1.ano = 2019
print(d1)

d2 = Data()
d2.dia = 7
d2.mes = 12
d2.ano = 2005
print(d2)