class Numero:
    def __init__(self,numero):
        self.numero = numero 
        
    def evaluarNum (self):
        if self.numero & 1:
            print("El numero es IMPAR")
            if self.numero == 7:
                print("El numero es un COMODIN")
        else:
            print("El numero es PAR")
            if self.numero == 10:
                print("El numero es un 10")
            
    def sumar (self,numerosumar):
        return self.numero + numerosumar

if __name__ == "__main__":
    
    numeroevaluar = Numero(int(input("Ingrese un numero:")))
    numeroevaluar.evaluarNum()
    sumatoria = numeroevaluar.sumar(10)
    print("La suma de es:\n",sumatoria)
      
    