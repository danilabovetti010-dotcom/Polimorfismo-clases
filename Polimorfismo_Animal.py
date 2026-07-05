class Animal:
    def hacerSonido(self):
        return "Sonido de animal"

class Perro(Animal):
    def hacerSonido(self):
        return "Guau"

class Gato(Animal):
    def hacerSonido(self):
        return "Miau"

mis_animales = [Perro(), Gato()]

for animal in mis_animales:
    print(animal.hacerSonido())