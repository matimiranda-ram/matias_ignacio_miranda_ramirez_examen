def mostrarMenu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    esValida = False
    opcionElegida = 0
    while not esValida:
        try:
            opcionElegida = int(input("Ingrese opción: "))
            if opcionElegida >= 1 and opcionElegida <= 6:
                esValida = True
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")
    return opcionElegida


def validarCodigo(codigo):
    return bool(codigo.strip())


def validarNombre(nombre):
    return bool(nombre.strip())


def validarCategoria(categoria):
    return bool(categoria.strip())


def validarSubcategoria(subcategoria):
    return bool(subcategoria.strip())


def validarMarca(marca):
    return bool(marca.strip())


def validarPaisOrigen(pais_origen):
    return bool(pais_origen.strip())


def validarEsElectrica(es_electrica):
    textoLimpio = es_electrica.strip().lower()
    return textoLimpio in ("s", "n")


def validarPrecio(precio):
    return type(precio) is int and precio > 0


def validarUnidades(unidades):
    return type(unidades) is int and unidades >= 0


def buscar_codigo(diccionario, codigo):
    codObjetivo = codigo.strip().upper()
    clavesMayusculas = [llave.upper() for llave in diccionario.keys()]
    return codObjetivo in clavesMayusculas


def unidades_categoria(herramientas, bodega, categoria):
    catFiltro = categoria.strip().lower()
    acumuladorUnidades = 0
    for cod, infoHerramienta in herramientas.items():
        if infoHerramienta[1].lower() == catFiltro and cod in bodega:
            acumuladorUnidades += bodega[cod][1]
    print(f"El total de unidades disponibles es: {acumuladorUnidades}")


def busqueda_precio(herramientas, bodega, p_min, p_max):
    listaResultados = []
    for cod, infoBodega in bodega.items():
        valor = infoBodega[0]
        stock = infoBodega[1]
        if valor >= p_min and valor <= p_max and stock > 0 and cod in herramientas:
            listaResultados.append(f"{herramientas[cod][0]}--{cod}")

    if not listaResultados:
        print("No hay herramientas en ese rango de precios.")
    else:
        listaResultados.sort()
        print(f"Las herramientas encontradas son: {listaResultados}")


def actualizar_precio(bodega, codigo, nuevo_precio):
    codFinal = codigo.strip().upper()
    if buscar_codigo(bodega, codFinal):
        bodega[codFinal][0] = nuevo_precio
        return True
    return False


def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, pais_origen, es_electrica, precio, unidades):
    codFinal = codigo.strip().upper()
    if buscar_codigo(herramientas, codFinal):
        return False

    herramientas[codFinal] = [
        nombre.strip(),
        categoria.strip(),
        subcategoria.strip(),
        marca.strip(),
        pais_origen.strip(),
        es_electrica
    ]
    bodega[codFinal] = [precio, unidades]
    return True


def eliminar_herramienta(herramientas, bodega, codigo):
    codFinal = codigo.strip().upper()
    existeEnAmbos = buscar_codigo(herramientas, codFinal) and buscar_codigo(bodega, codFinal)
    if existeEnAmbos:
        herramientas.pop(codFinal)
        bodega.pop(codFinal)
        return True
    return False


def main():
    herramientas = {
        'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
        'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
        'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
        'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
        'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
        'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True]
    }

    bodega = {
        'H001': [89990, 8],
        'H002': [12990, 15],
        'H003': [149990, 3],
        'H004': [199990, 0],
        'H005': [34990, 6],
        'H006': [79990, 4]
    }

    opcionActual = 0
    while opcionActual != 6:
        mostrarMenu()
        opcionActual = leer_opcion()

        if opcionActual == 1:
            catConsulta = input("Ingrese categoría a consultar: ")
            unidades_categoria(herramientas, bodega, catConsulta)

        elif opcionActual == 2:
            esRangoCorrecto = False
            precioMin = 0
            precioMax = 0
            while not esRangoCorrecto:
                try:
                    precioMin = int(input("Ingrese precio mínimo: "))
                    precioMax = int(input("Ingrese precio máximo: "))
                    if precioMin < 0 or precioMax < 0 or precioMin > precioMax:
                        print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                    else:
                        esRangoCorrecto = True
                except ValueError:
                    print("Debe ingresar valores enteros")

            busqueda_precio(herramientas, bodega, precioMin, precioMax)

        elif opcionActual == 3:
            repetirProceso = "s"
            while repetirProceso == "s":
                codEditar = input("Ingrese código de la herramienta: ").upper()
                esPrecioCorrecto = False
                montoNuevo = 0
                while not esPrecioCorrecto:
                    try:
                        montoNuevo = int(input("Ingrese nuevo precio: "))
                        if montoNuevo > 0:
                            esPrecioCorrecto = True
                        else:
                            print("Error: El precio debe ser un número entero mayor que cero.")
                    except ValueError:
                        print("Error: Debe ingresar un valor entero válido.")

                if actualizar_precio(bodega, codEditar, montoNuevo):
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                repetirProceso = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                while repetirProceso not in ("s", "n"):
                    repetirProceso = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

        elif opcionActual == 4:
            codNuevo = input("Ingrese código de la herramienta: ")
            if not validarCodigo(codNuevo):
                print("Error: El código no puede estar vacío.")
                continue

            nomNuevo = input("Ingrese nombre: ")
            if not validarNombre(nomNuevo):
                print("Error: El nombre no puede estar vacío.")
                continue

            catNueva = input("Ingrese categoría: ")
            if not validarCategoria(catNueva):
                print("Error: La categoría no puede estar vacía.")
                continue

            subcatNueva = input("Ingrese subcategoría: ")
            if not validarSubcategoria(subcatNueva):
                print("Error: La subcategoría no puede estar vacía.")
                continue

            marcaNueva = input("Ingrese marca: ")
            if not validarMarca(marcaNueva):
                print("Error: La marca no puede estar vacía.")
                continue

            paisNuevo = input("Ingrese país de origen: ")
            if not validarPaisOrigen(paisNuevo):
                print("Error: El país de origen no puede estar vacío.")
                continue

            esElectricaStr = input("¿Es eléctrica? (s/n): ")
            if not validarEsElectrica(esElectricaStr):
                print("Error: Debe ingresar 's' o 'n'.")
                continue

            esElectricaValor = esElectricaStr.strip().lower() == "s"

            try:
                precioNuevo = int(input("Ingrese precio: "))
            except ValueError:
                print("Error: El precio debe ser un número entero.")
                continue

            if not validarPrecio(precioNuevo):
                print("Error: El precio debe ser un número entero mayor que cero.")
                continue

            try:
                unidadesNuevas = int(input("Ingrese unidades: "))
            except ValueError:
                print("Error: Las unidades deben ser un número entero.")
                continue

            if not validarUnidades(unidadesNuevas):
                print("Error: Las unidades deben ser un número entero mayor o igual a cero.")
                continue

            fueAgregada = agregar_herramienta(
                herramientas, bodega, codNuevo, nomNuevo,
                catNueva, subcatNueva, marcaNueva, paisNuevo,
                esElectricaValor, precioNuevo, unidadesNuevas
            )
            if fueAgregada:
                print("Herramienta agregada")
            else:
                print("El código ya existe")

        elif opcionActual == 5:
            codBorrar = input("Ingrese código de la herramienta a eliminar: ").upper()
            if eliminar_herramienta(herramientas, bodega, codBorrar):
                print("Herramienta eliminada")
            else:
                print("El código no existe")

        elif opcionActual == 6:
            print("Programa finalizado.")


if __name__ == "__main__":
    main()