'''
Crea una clase "Tienda" con propiedades para el nombre de la tienda y
una lista de productos disponibles, y métodos para añadir o
eliminar productos de la lista y para obtener la lista completa de productos.
'''

class Tienda:
    def __init__(self, nombre, lista):
        self.nombre = nombre
        self.lista = lista
        
    def showLista(self):
        for i in range (len(self.lista)):
            producto = self.lista[i]
            print(f"{i + 1}. {producto}")
    
    def addProducto(self, newProducto):
        self.lista.append(newProducto)
        
    def deleteProducto(self, delProducto):
        self.lista.remove(delProducto)
