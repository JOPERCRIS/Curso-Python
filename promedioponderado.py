def pedir_calificaciones():
    promedioponderado = []
    cantidad = int(input("¿Cuántas calificaciones vas a ingresar? "))
    for i in range(cantidad):
        nota = float(input(f"Ingrese la calificación #{i + 1}: "))
        while nota < 0 or nota > 5:
            print(" Calificación inválida. Debe estar entre 0 y 5.")
            nota = float(input(f"Reingrese la calificación #{i + 1}: "))
        promedioponderado.append(nota)
      
    return promedioponderado

def calcular_promedio(promedioponderado):
    return sum(promedioponderado) / len(promedioponderado)

def mostrar_resultado(promedio):
    print(f"Promedio final: {promedio:.2f}")
    if promedio >= 3.0:
        print(" ¡Aprobaste!")
    else:
        print(" No aprobaste. ¡Sigue intentando!")
    print("¡Gracias por usar la calculadora de promedio ponderado!")
        
def main():
    print("=== Calculadora de Promedio ===")
    promedioponderado = pedir_calificaciones()
    promedio = calcular_promedio(promedioponderado)
    mostrar_resultado(promedio)
    
if __name__ == "__main__":
    main()
