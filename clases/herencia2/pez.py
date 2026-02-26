from clases.herencia2.animal import Animal

class Pez(Animal):
    def __init__(self, especie, nombre):
        super().__init__(especie, nombre)