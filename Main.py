from Carga import Carga
from math import sqrt

# Programa que calcula la fuerza neta resultante sobre una carga objetiva debido a la presencia 
# de otras cargas utilizando la ley de Coulomb.
# 
# Integrantes:
# RODERICK UZIEL CALDERA TORREZ
# STALIN JOSUE CORDOBA GUILLEN
# CAMILO DARIO GALEANO VARGAS

def posicionCarga():

    while True:

        posicion = input()

        # La condicional que verifica si el usuario ingresó la posición en el formato correcto (x, y)
        if not posicion.count(',') == 1 or not posicion.startswith('(') or not posicion.endswith(')'):
            
            print("Formato inválido. Ingrese la posición en formato (x, y):")
        else:

            posicion = posicion.replace(' ', '')  # Eliminar espacios en blanco
            posicion = posicion.replace('(', '')  # Eliminar paréntesis
            posicion = posicion.replace(')', '')  # Eliminar paréntesis
                
            posicion = posicion.split(',')
                
            abscisa = float(posicion[0])
            ordenada = float(posicion[1])

            return abscisa, ordenada

def definirCantidad():

    while True:

        respuesta = int(input())

        # La condicional que verifica si el usuario ingresó una cantidad válida (un número entero positivo)
        if respuesta <= 0:
            
            print("Ingrese una cantidad válida")
        else:

            return respuesta

# Función 'Main'
def main():    

    cargas = [] # Lista para almacenar las cargas ingresadas

    print("Ingrese la cantidad de cargas que desea ingresar:")
    n = definirCantidad()

    # Bucle para ingresar cierta cantidad de cargas
    while n > 0:

        print(f"\nCarga eléctrica #{len(cargas) + 1}")
        print("Ingrese la magnitud de la carga:")
        q = float(input())

        print("Ingrese la posición de la carga en formato (x, y):")

        posicionX, posicionY = posicionCarga()

        carga = Carga(q, posicionX, posicionY)

        cargas.append(carga) # Se agrega la carga a la lista de cargas

        n -= 1

    print("\nIngrese la magnitud de la carga objetiva:")

    q = float(input())

    print("Ingrese la posición de la carga objetiva:")

    posicionX, posicionY = posicionCarga()

    # Se crea la Carga Objetiva
    cargaObjetiva = Carga(q, posicionX, posicionY)

    vectorFuerzaNeta = [0, 0] # Vector para almacenar la fuerza neta resultante
    k = 9 * (10 ** 9) # Constante de Coulomb

    n += 1

    # Ciclo 'for' para calcular la fuerza neta
    for carga in cargas:

        # Calcula la distancia entre la carga objetiva y cada una de las cargas ingresadas
        distanciaX = cargaObjetiva.obtenerPosicionX() - carga.obtenerPosicionX()
        distanciaY = cargaObjetiva.obtenerPosicionY() - carga.obtenerPosicionY()
        
        # Las distancias se almacenan en un vector
        v = [distanciaX, distanciaY]
        magnitud = sqrt(v[0] ** 2 + v[1] ** 2)

        # Calcula el vector unitario en la dirección de la fuerza
        vectorUnitario = [v[0] / magnitud, v[1] / magnitud]

        # Calcula la distancia entre la carga objetiva y cada una de las cargas ingresadas
        distancia = (v[0] ** 2) + (v[1] ** 2)

        # Calcula la fuerza entre la carga objetiva y cada una de las cargas ingresadas utilizando la ley de Coulomb
        fuerza = (k) * ((cargaObjetiva.obtenerCarga() * carga.obtenerCarga()) / distancia)

        vectorFuerza = [fuerza * vectorUnitario[0], fuerza * vectorUnitario[1]]

        vectorFuerzaNeta[0] += vectorFuerza[0]
        vectorFuerzaNeta[1] += vectorFuerza[1]

        n += 1

    # RESULTADOS
    print("\nVector fuerza neta:")
    print(f"[{vectorFuerzaNeta[0]:.10f}N]\n[{vectorFuerzaNeta[1]:.10f}N]")
    print(f"\nMagnitud: {sqrt(vectorFuerzaNeta[0] ** 2 + vectorFuerzaNeta[1] ** 2):.10f}")

main()