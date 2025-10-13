from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nome, idade):
        self.__nome = nome
        self.__idade = idade

    @abstractmethod
    def emitir_som(self):
        pass

    def descrever (self):
        return f"Nome: {self.__nome} \nIdade: {self.__idade}"
    

class IVoador (Animal):
    def voar(self):
        pass

class INadador (Animal):
    def nadar(self):
        pass


class Mamifero (Animal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)


class Ave (Animal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)



class Leao (Mamifero):
    def emitir_som(self):
        return "Rugido"
    
class Pinguim (Ave, INadador):
    def emitir_som(self):
        return "Grasnido"
    
    def nadar(self):
        return "Nadando..."

class Aguia (Ave, IVoador):
    def emitir_som(self):
        return "Canto"
    
    def voar(self):
        return "Voando..."
    

    


