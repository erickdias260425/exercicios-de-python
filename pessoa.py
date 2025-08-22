from class_carro import Carro #importando a classe Carro

class Pessoa:
    def __init__(self,nome,idade,cidade,class_carro:Carro):
        self.nome = nome 
        self.idade = idade
        self.cidade = cidade
        self.class_carro = class_carro

    def apresentar(self):
        print(f"Olá sou o {self.nome} tenho {self.idade} anos e moro {self.cidade}")
    def digirir(self):
        print(f"{self.nome} está diringindo o {self.class_carro.marca} {self.class_carro.modelo} {self.class_carro.cor} {self.class_carro.ano}")
        self.class_carro.acelerar()
        
meu_carro = Carro ("ford", "fiesta", "vermelho", "2016")
pessoa1 = Pessoa ("Renato", "16", "São Paulo", meu_carro)

pessoa1.apresentar()
pessoa1.digirir()
