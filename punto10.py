'''
Crea una clase "Libro" con propiedades para el título,
el autor, el género y el número de páginas, y métodos
para obtener y establecer estas propiedades, así como
un método para comprobar si el libro es de ficción o no.
'''

class Libro:
    def __init__(self, autor, genero, numPaginas):
        self.autor = autor
        self.genero = genero
        self.numPaginas = numPaginas

    def esFiccion(self):
        if self.genero == "Ficcion" or self.genero == "ficcion":
            return True
        else:
            return False