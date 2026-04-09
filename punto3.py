'''
Crea una clase "Producto" con propiedades para el nombre,
el precio y el stock disponible, y métodos para aumentar o disminuir el stock.
'''

class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = int(precio)
        self.stock = int(stock)
    
    def aumStock(self):
        self.stock = self.stock + 1
        
    def dimStock(self):
        self.stock = self.stock - 1