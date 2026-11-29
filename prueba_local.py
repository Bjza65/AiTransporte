
from validaciones import validar_base
from busqueda import buscar_ruta

# ==========================================
# BASE DE CONOCIMIENTO TEMPORAL
# ==========================================

ESTACIONES = {
    "E1": "Centro Histórico",
    "E2": "Bocagrande",
    "E3": "Manga",
    "E4": "Getsemaní",
    "E5": "Castillo San Felipe",
    "E6": "Pie de la Popa",
    "E7": "Crespo",
    "E8": "Marbella",
    "E9": "Estación aislada"
}

SERVICIOS = {
    "B1": ["E1", "E2", "E3", "E6"],
    "B2": ["E1", "E4", "E5", "E7"],
    "B3": ["E2", "E5", "E6", "E8", "E7"]
}

CONEXIONES = [
    ("E1", "E2", "B1", 5),
    ("E1", "E4", "B2", 7),
    ("E2", "E3", "B1", 4),
    ("E2", "E5", "B3", 4),
    ("E3", "E6", "B1", 6),
    ("E4", "E5", "B2", 3),
    ("E5", "E6", "B3", 5),
    ("E5", "E7", "B2", 5),
    ("E6", "E8", "B3", 4),
    ("E7", "E8", "B3", 6)
]


# ==========================================
# FUNCIONES AUXILIARES DE PRUEBA
# ==========================================

def comprobar(nombre, condicion):
    if condicion:
        print(f"[OK] {nombre}")
    else:
        print(f"[ERROR] {nombre}")


def probar_ruta(origen, destino, tiempo_esperado):

    resultado = buscar_ruta(
        origen,
        destino,
        ESTACIONES,
        CONEXIONES
    )

    if resultado is None:
        comprobar(
            f"Ruta {origen} -> {destino}",
            False
        )
        return

    tiempo = resultado["tiempo_total"]

    recorrido = " -> ".join(
        paso["estacion"]
        for paso in resultado["ruta"]
    )

    comprobar(
        f"Ruta {origen} -> {destino}: {tiempo} minutos",
        tiempo == tiempo_esperado
    )

    print(f"     Recorrido: {recorrido}")


# ==========================================
# EJECUCIÓN DE PRUEBAS
# ==========================================

print("\n====================================")
print(" PRUEBAS DEL SISTEMA INTELIGENTE")
print("====================================")

print("\n1. VALIDACIÓN DE LA BASE DE CONOCIMIENTO")

errores = validar_base(
    ESTACIONES,
    SERVICIOS,
    CONEXIONES
)

comprobar(
    "La base de conocimiento es válida",
    len(errores) == 0
)

for error in errores:
    print("ERROR:", error)


print("\n2. PRUEBAS DEL ALGORITMO A*")

probar_ruta("E1", "E7", 14)
probar_ruta("E3", "E7", 13)
probar_ruta("E2", "E7", 9)
probar_ruta("E7", "E1", 14)


print("\n3. CASOS ESPECIALES")

# Origen y destino iguales
resultado = buscar_ruta(
    "E1", "E1", ESTACIONES, CONEXIONES
)

comprobar(
    "Origen y destino iguales: 0 minutos",
    resultado is not None
    and resultado["tiempo_total"] == 0
)

# Destino aislado
resultado = buscar_ruta(
    "E1", "E9", ESTACIONES, CONEXIONES
)

comprobar(
    "Detecta que no existe una ruta",
    resultado is None
)

# Estación inexistente
resultado = buscar_ruta(
    "E1", "E99", ESTACIONES, CONEXIONES
)

comprobar(
    "Rechaza estaciones inexistentes",
    resultado is None
)


print("\n====================================")
print(" FINALIZACIÓN DE LAS PRUEBAS")
print("====================================")
