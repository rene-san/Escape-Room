from habitacion import Habitacion
from objeto import Objeto

print("=== ESCAPE ROOM ===")
print("Te encuentras en una casa maldita, atrapado, debes de escapar para sobrevivir")

sala = Habitacion("Sala", "Un sillón viejo y un reloj que no deja de sonar pero esta detenido a las 3:15")
cocina = Habitacion("Cocina", "Una cocina con un olor extraño, hay un cuchillo en la mesa y una nevera que no abre")    
sotano = Habitacion("Sótano", "Un sótano oscuro y húmedo, con una escalera que lleva a la oscuridad y un olor a moho")

sala.conectar("norte", cocina)
cocina.conectar("sur", sala)
cocina.conectar("abajo", sotano)
sotano.conectar("arriba", cocina)

sala.agregar_objeto(Objeto("Llave", "Una llave oxidada que parece abrir algo"))
cocina.agregar_objeto(Objeto("Cuchillo", "Un cuchillo afilado con manchas de sangre"))  

sala.describir()
cocina.describir()

