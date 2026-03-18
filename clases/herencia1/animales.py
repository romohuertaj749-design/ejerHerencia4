#clase base
class Animal(object):

    def __init__(self,especie,nombre):
        self.especie = especie
        self.nombre = nombre
    
    def __str__(self):
        return self.especie +""+self.nombre
    
    #Metodo funcional
    def respirar(self):
        print("Respirando")