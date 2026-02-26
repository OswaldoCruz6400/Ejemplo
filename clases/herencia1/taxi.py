from clases.herencia1.vehiculo import Vehiculo 

class Taxi(Vehiculo):
    def __init__(self, matricula, modelo, potenciaCV,numerolicencia):
        super().__init__(matricula, modelo, potenciaCV)
        self.numerolicencia=numerolicencia
    
    def __srt__(self):
        return super().__srt__()+" "+str(self.numerolicencia)
    
    def subirpasajeros(self):
        print('Subir pasajeros...')

    def cobrarcuota(self):
        print('Cobrar cuotas...')
    