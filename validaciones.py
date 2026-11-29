def validar_base(estaciones, servicios, conexiones):
    errores = []

    for origen, destino, servicio, tiempo in conexiones:

        if origen not in estaciones:
            errores.append(f"Estación inexistente: {origen}")

        if destino not in estaciones:
            errores.append(f"Estación inexistente: {destino}")

        if origen == destino:
            errores.append(
                f"Conexión inválida: {origen} no puede conectarse consigo misma"
            )

        if servicio not in servicios:
            errores.append(f"Servicio inexistente: {servicio}")

        if not isinstance(tiempo, (int, float)) or isinstance(tiempo, bool) or tiempo <= 0:
            errores.append(
                f"Tiempo inválido en conexión {origen}-{destino}"
            )

        if servicio in servicios:
            ruta = servicios[servicio]

            pares_validos = [
                (ruta[i], ruta[i + 1])
                for i in range(len(ruta) - 1)
            ]

            if (
                (origen, destino) not in pares_validos
                and (destino, origen) not in pares_validos
            ):
                errores.append(
                    f"La conexión {origen}-{destino} "
                    f"no pertenece al servicio {servicio}"
                )

    return errores