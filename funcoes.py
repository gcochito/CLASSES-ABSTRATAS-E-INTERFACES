from classes import *

def interagir_no_zoologico (animais):
    for animal in animais:
        print("")
        print(animal.descrever())
        print("Som:", animal.emitir_som())

        if isinstance(animal, IVoador):
            print(animal.voar())
        if isinstance(animal, INadador):
            print(animal.nadar())

animais = [
    Leao("Cacique (Leão)", 10),
    Pinguim("Sergio (Pinguim)", 2),
    Aguia("Careca (Aguia)", 7)
]
