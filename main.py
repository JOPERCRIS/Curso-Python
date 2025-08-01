def saludar(nombre):
    print(f"Hola, {nombre}")
    print("¿Cómo estás?")
    

def main():
    nombre = input("Ingrese su nombre: ")
    nombresaludo = saludar(nombre)
    print(f"Tu nombre es: {nombresaludo}")
    
if __name__ == "__main__":
    main()
    
