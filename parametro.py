def parametro(numero):
    #imprime numero es par o impar #
    #si es 10 o 7 que tambien lo señale#
    if numero % 2 == 0 :
        print(f"El numero ingresado es PAR")
    else:
        print(f"El numero ingresado es IMPAR")
        #imprime mensaje de valores especificos#
    if numero == 10:
        print(f"EL NUMERO INGRESADO ES 10")
    elif numero == 7:   
        print(f"EL NUMERO ES UN MODIDÍN")
    
def main():
    numero = int(input("Ingrese un numero: "))
    parametro(numero)
  #PRINCIPAL #    
if __name__ == "__main__":
    main()
   