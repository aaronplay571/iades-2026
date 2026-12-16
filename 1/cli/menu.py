from pydantic import ValidationError

from schemas import RepuestoCreate, RepuestoUpdate
from repository import (
    agregar_repuesto,
    listar_repuestos,
    buscar_repuesto,
    buscar_por_id,
    actualizar_repuesto,
    eliminar_repuesto
)
from services import cargar_csv, exportar_csv


def mostrar_repuesto(repuesto) -> None:
    print("\n------------------------------")
    print(f"ID: {repuesto.id}")
    print(f"Nombre: {repuesto.nombre}")
    print(f"Marca: {repuesto.marca}")
    print(f"Modelo: {repuesto.modelo_auto}")
    print(f"Categoría: {repuesto.categoria}")
    print(f"Precio: ${repuesto.precio}")
    print(f"Stock: {repuesto.stock}")
    print(f"Fecha de ingreso: {repuesto.fecha_ingreso}")
    print(f"Última modificación: {repuesto.fecha_modificado}")
    print("------------------------------")


def menu_agregar() -> None:
    print("\n--- AGREGAR REPUESTO ---")

    try:
        datos = RepuestoCreate(
            nombre=input("Nombre: "),
            marca=input("Marca: "),
            modelo_auto=input("Modelo del auto: "),
            categoria=input("Categoría: "),
            precio=float(input("Precio: ")),
            stock=int(input("Stock: "))
        )

        repuesto = agregar_repuesto(datos)
        print(f"\nRepuesto agregado. ID: {repuesto.id}")

    except ValueError:
        print("\nError: ingresá un número válido para precio y stock.")

    except ValidationError as error:
        print("\nDatos incorrectos:")
        print(error)


def menu_listar() -> None:
    repuestos = listar_repuestos()

    if not repuestos:
        print("\nNo hay repuestos registrados.")
        return

    for repuesto in repuestos:
        mostrar_repuesto(repuesto)


def menu_buscar() -> None:
    texto = input("\nIngresá el nombre o marca: ")
    resultados = buscar_repuesto(texto)

    if not resultados:
        print("\nNo se encontraron repuestos.")
        return

    for repuesto in resultados:
        mostrar_repuesto(repuesto)


def menu_actualizar() -> None:
    try:
        id_repuesto = int(input("\nIngresá el ID del repuesto: "))
        repuesto = buscar_por_id(id_repuesto)

        if repuesto is None:
            print("\nNo existe ese repuesto.")
            return

        mostrar_repuesto(repuesto)

        print("\nDejá vacío lo que no quieras modificar.")

        precio = input("Nuevo precio: ")
        stock = input("Nuevo stock: ")

        cambios = {}

        if precio != "":
            cambios["precio"] = float(precio)

        if stock != "":
            cambios["stock"] = int(stock)

        if not cambios:
            print("\nNo ingresaste ningún cambio.")
            return

        datos = RepuestoUpdate(**cambios)

        actualizar_repuesto(id_repuesto, datos)
        print("\nRepuesto actualizado correctamente.")

    except ValueError:
        print("\nIngresá un número válido.")

    except ValidationError as error:
        print("\nDatos incorrectos:")
        print(error)


def menu_eliminar() -> None:
    try:
        id_repuesto = int(input("\nIngresá el ID del repuesto: "))
        repuesto = buscar_por_id(id_repuesto)

        if repuesto is None:
            print("\nNo existe ese repuesto.")
            return

        mostrar_repuesto(repuesto)

        confirmacion = input("\n¿Seguro que querés eliminarlo? (s/n): ")

        if confirmacion.lower() == "s":
            eliminar_repuesto(id_repuesto)
            print("\nRepuesto eliminado.")
        else:
            print("\nOperación cancelada.")

    except ValueError:
        print("\nIngresá un ID válido.")


def menu_carga_masiva() -> None:
    ruta = input("\nIngresá la ruta del archivo CSV: ")

    try:
        cargar_csv(ruta)
    except FileNotFoundError:
        print("\nNo se encontró el archivo.")
    except OSError as error:
        print(f"\nError al leer el archivo: {error}")


def ejecutar_menu() -> None:
    while True:
        print("\n========== REPUESTOS ==========")
        print("1. Agregar repuesto")
        print("2. Listar repuestos")
        print("3. Buscar repuesto")
        print("4. Actualizar repuesto")
        print("5. Eliminar repuesto")
        print("6. Carga masiva desde CSV")
        print("7. Exportar a CSV")
        print("0. Salir")
        print("===============================")

        opcion = input("Seleccioná una opción: ")

        if opcion == "1":
            menu_agregar()

        elif opcion == "2":
            menu_listar()

        elif opcion == "3":
            menu_buscar()

        elif opcion == "4":
            menu_actualizar()

        elif opcion == "5":
            menu_eliminar()

        elif opcion == "6":
            menu_carga_masiva()

        elif opcion == "7":
            exportar_csv()

        elif opcion == "0":
            print("\n¡Hasta luego!")
            break

        else:
            print("\nOpción inválida. Intentá nuevamente.")