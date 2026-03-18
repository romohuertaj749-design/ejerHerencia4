#referenciar las clases
from clases.herencia2.peces import Pez
from clases.herencia2.perros import Perro
from clases.herencia2.gatos import Gato

def main():
    #crear objeto de la clase
    pz = Pez("payaso", "nemo", "con defecto") #Aqui van los valores de las propiedades
    #Imprimir el objeto
    print(pz)
    #Llamada a los objetos funcionales
    pz.respirar()
    pz.nadar()
    
    
    #crear el objeto
    
    pr = Perro("Yaqui", "Cooper", 23)
    print(pr)
    pr.respirar()
    pr.ladrar()

    #crear objeto
    gt = Gato("Persa", "Garfiel", 60)
    print(gt)
    gt.respirar()
    gt.maullar()
    
if __name__ == "__main__":
    main()