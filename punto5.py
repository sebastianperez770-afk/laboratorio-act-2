'''
Crea una clase "Círculo" con propiedades para el radio y el diámetro,
y métodos para calcular el área y la circunferencia del círculo.
'''

class Circulo:
    def __init__(self, radio, diametro):
        self.radio = int(radio)
        self.diametro = int(diametro)
        
    def calArea(self):
        self.area = 3.14 * self.radio ** 2
        
    def calCircunferencia(self):
        self.circunferencia = 2 * 3.14 * self.radio
