
from estaciones import ESTACIONES
from conexiones import SERVICIOS, CONEXIONES
from validaciones import validar_base
from busqueda import buscar_ruta


def mostrar_estaciones():
    print("\n========== ESTACIONES DISPONIBLES ==========")

    for codigo, nombre in ESTACIONES.items():
        print(f"{codigo} - {nombre}")


def mostrar_resultado(resultado, origen):

    print("\n========== RESULTADO DE LA BÚSQUEDA ==========")

    if resultado is None:
        print("No existe una ruta entre las estaciones seleccionadas.")
        return

    print("\nRecorrido encontrado:")

    ruta = resultado["ruta"]

    for i, paso in enumerate(ruta):

        codigo = paso["estacion"]
        nombre = ESTACIONES[codigo]

        if i == 0:
            print(f"{codigo} - {nombre} (Origen)")
        else:
            print(
                f" -> {codigo} - {nombre}"
                f" | Servicio: {paso['servicio']}"
                f" | Tiempo: {paso['tiempo']} min"
            )

    servicios = resultado["servicios"]

    print("\nServicios utilizados:")

    if servicios:
        print(" -> ".join(servicios))
    else:
        print("No se requiere utilizar servicios.")

    print(
        f"\nTiempo mínimo de desplazamiento: "
        f"{resultado['tiempo_total']} minutos"
    )


def main():

    print("=" * 55)
    print(" SISTEMA INTELIGENTE DE BÚSQUEDA DE RUTAS")
    print("=" * 55)

    # Validar la base de conocimiento
    errores = validar_base(
        ESTACIONES,
        SERVICIOS,
        CONEXIONES
    )

    if errores:
        print("\nERRORES EN LA BASE DE CONOCIMIENTO:")

        for error in errores:
            print(f"- {error}")

        return

    print("\nBase de conocimiento validada correctamente.")

    # Mostrar estaciones
    mostrar_estaciones()

    # Solicitar origen y destino
    origen = input("\nSeleccione la estación de origen: ").strip().upper()

    destino = input("Seleccione la estación de destino: ").strip().upper()

    # Validar selección
    if origen not in ESTACIONES:
        print("\nError: la estación de origen no existe.")
        return

    if destino not in ESTACIONES:
        print("\nError: la estación de destino no existe.")
        return

    # Ejecutar búsqueda A*
    print("\nBuscando la ruta de menor tiempo...")

    resultado = buscar_ruta(
        origen,
        destino,
        ESTACIONES,
        CONEXIONES
    )

    # Mostrar resultado
    mostrar_resultado(resultado, origen)


if __name__ == "__main__":
    main()
