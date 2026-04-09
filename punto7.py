'''Crea una clase "Banco" con propiedades para el nombre del banco
y la tasa de interés, y métodos para calcular el interés
que se obtendría en una cantidad determinada de dinero y el tiempo que se tardaría en duplicar esa cantidad.'''

class Banco:
    def __init__(self, nombre, tasaInteres):
        self.nombre = nombre
        self.tasaInteres = tasaInteres
        
    def calInteres(self, dinero, tiempo):
        interes = dinero * self.tasaInteres * tiempo
        return interes
    
    def calDuplicado(self):
        duplicado = 72 / self.tasaInteres
        return duplicado
    
