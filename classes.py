from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nome, idade):
        self.__nome = nome
        self.__idade = idade

    @abstractmethod
    def emitir_som(self):
        pass

    def descrever (self):
        return f"Nome: {self.__nome} \n Idade: {self.__idade}"
    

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
        return super().emitir_som("Rugido")
    
class Pinguim (Ave, INadador):
    def emitir_som(self):
        return super().emitir_som()
    
    def nadar(self):
        return super().nadar()

class Aguia (Ave, IVoador):
    def emitir_som(self):
        return super().emitir_som()
    
    def voar(self):
        return super().voar()
    

    


