'''
Crea una clase "Rectángulo" con propiedades para la longitud
y la anchura, y métodos para calcular el área y el perímetro del rectángulo.
'''

class Rectangulo:
    def __init__(self, longitud, anchura):
        self.longitud = int(longitud)
        self.anchura = int(anchura)
    
    def calArea(self):
        self.area = self.longitud * self.anchura
        
    def calPerimetro(self):
        self.perimetro = 2 * (self.longitud + self.anchura)