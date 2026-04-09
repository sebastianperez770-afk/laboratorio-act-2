'''
Crea una clase "Estudiante" con propiedades para el nombre,
la edad y la carrera, y métodos para obtener y establecer estas propiedades,
así como un método para calcular la nota media de un conjunto de exámenes.
'''

class Estudiante:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera
        
    #Gets
    def getNombre(self):
        return self.nombre
    
    def getEdad(self):
        return self.edad
    
    def getCarrera(self):
        return self.carrera
    
    #Sets
    def setNombre(self, nombre):
        self.nombre = nombre
        
    def setEdad(self, edad):
        self.edad = int(edad)
        
    def setCarrera(self, carrera):
        self.carrera = carrera

    #Promedio Notas
    def calNotas(self, notas):
        if len(notas) > 0:
            promedio = sum(notas) / len(notas)
            return promedio
        elif len(notas = 0):
            return (f"No introduciste notas.")
        else:
            return (f"Introduciste un valor inválido.")