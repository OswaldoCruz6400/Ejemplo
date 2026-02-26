from clases.herencia1.vehiculo import Vehiculo 

class Particular(Vehiculo):
    def __init__(self, matricula, modelo, potenciaCV,numeroplazas):
        super().__init__(matricula, modelo, potenciaCV)
        self.numeroplazas=numeroplazas
    def __srt__(self):
        return super().__srt__()+" "+str(self.numeroplazas)
    
    def pasear(self):
        print('Pasear...')

    def iralsuper(self):
        print('Ir al super...')