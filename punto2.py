import datetime

'''
Crea una clase "Coche" con propiedades para la marca,
el modelo y el año de fabricación, y un método para obtener el número de
años que ha pasado desde que se fabricó el coche.
'''

class Coche:
    def __init__(self, marca, modelo, year):
        self.marca = marca
        self.modelo = modelo
        self.year = int(year)
   
    def fabricationyear(self):
        currentYear = datetime.date.today().year
        self.years = currentYear - self.year
        
        print (f"Años que pasaron desde que se fabricó el coche: {self.years}")
        
