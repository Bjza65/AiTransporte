import heapq
from collections import deque


def construir_grafo(estaciones, conexiones):
    
    """
    Construye un grafo no dirigido a partir de las conexiones.
    Cada conexión contiene:
    (origen, destino, servicio, tiempo)
    """

    grafo = {codigo: [] for codigo in estaciones}

    for origen, destino, servicio, tiempo in conexiones:
        grafo[origen].append((destino, servicio, tiempo))
        grafo[destino].append((origen, servicio, tiempo))

    return grafo


def calcular_heuristica(grafo, destino, tiempo_minimo):
    
    """
    Calcula la heurística mediante BFS.

    Determina el menor número de conexiones desde cada
    estación hasta el destino y lo multiplica por el
    menor tiempo registrado en la red.
    
    """

    distancias = {estacion: float("inf") for estacion in grafo}

    distancias[destino] = 0

    cola = deque([destino])

    while cola:
        actual = cola.popleft()

        for vecino, servicio, tiempo in grafo[actual]:

            if distancias[vecino] == float("inf"):
                distancias[vecino] = distancias[actual] + 1
                cola.append(vecino)

    heuristica = {
        estacion: distancias[estacion] * tiempo_minimo
        for estacion in grafo
    }

    return heuristica


def buscar_ruta(origen, destino, estaciones, conexiones):

    # Validar las estaciones solicitadas
    if origen not in estaciones or destino not in estaciones:
        return None

    # Si origen y destino son iguales
    if origen == destino:
        return {
            "ruta": [
                {
                    "estacion": origen,
                    "servicio": None,
                    "tiempo": 0
                }
            ],
            "tiempo_total": 0,
            "servicios": []
        }

    # Construir el grafo
    grafo = construir_grafo(estaciones, conexiones)

    # Obtener el menor tiempo de conexión
    tiempo_minimo = min(
        tiempo for _, _, _, tiempo in conexiones
    )

    # Calcular la heurística para el destino solicitado
    heuristica = calcular_heuristica(
        grafo,
        destino,
        tiempo_minimo
    )

    # No existe conexión posible con el destino
    if heuristica[origen] == float("inf"):
        return None

    # Inicializar estructuras de búsqueda
    distancias = {
        estacion: float("inf")
        for estacion in estaciones
    }

    distancias[origen] = 0

    anteriores = {}

    # Cola de prioridad: (f(n), g(n), estación)
    cola = [
        (heuristica[origen], 0, origen)
    ]

    while cola:

        f_actual, costo_actual, actual = heapq.heappop(cola)

        # Ignorar estados desactualizados
        if costo_actual > distancias[actual]:
            continue

        # Llegamos al destino
        if actual == destino:
            break

        # Explorar conexiones vecinas
        for vecino, servicio, tiempo in grafo[actual]:

            nuevo_costo = costo_actual + tiempo

            if nuevo_costo < distancias[vecino]:

                distancias[vecino] = nuevo_costo

                anteriores[vecino] = (
                    actual,
                    servicio,
                    tiempo
                )

                nuevo_f = nuevo_costo + heuristica[vecino]

                heapq.heappush(
                    cola,
                    (nuevo_f, nuevo_costo, vecino)
                )

    # Comprobar si existe una solución
    if distancias[destino] == float("inf"):
        return None

    # Reconstruir la ruta
    ruta = []
    actual = destino

    while actual != origen:

        anterior, servicio, tiempo = anteriores[actual]

        ruta.append({
            "estacion": actual,
            "servicio": servicio,
            "tiempo": tiempo
        })

        actual = anterior

    ruta.append({
        "estacion": origen,
        "servicio": None,
        "tiempo": 0
    })

    ruta.reverse()

    # Obtener servicios sin repetir los consecutivos
    servicios_usados = []

    for paso in ruta:
        servicio = paso["servicio"]

        if servicio is not None:
            if not servicios_usados or servicios_usados[-1] != servicio:
                servicios_usados.append(servicio)

    return {
        "ruta": ruta,
        "tiempo_total": distancias[destino],
        "servicios": servicios_usados
    }
