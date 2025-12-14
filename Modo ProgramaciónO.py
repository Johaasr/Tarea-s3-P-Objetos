#Función que calcula la temperatura promedio de una semana 

class ClimaSemanal:
    def __init__(self):
        self.__temperaturas = []  # Atributo encapsulado

    def ingresar_temperaturas(self):
    #Entrada de datos 7 días
        for dia in range(1, 8):
            temp = float(input(f"Ingrese la temperatura del día {dia}: "))
            self.__temperaturas.append(temp)

    def calcular_promedio(self):
        return sum(self.__temperaturas) / len(self.__temperaturas)


# Programa principal
clima = ClimaSemanal()
clima.ingresar_temperaturas()
promedio = clima.calcular_promedio()

print(f"\nEl promedio semanal del clima es: {promedio:.2f} °C")
