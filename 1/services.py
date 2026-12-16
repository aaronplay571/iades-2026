import csv
from datetime import datetime
from peewee import IntegrityError
from models import Repuesto
from schemas import RepuestoCreate
from repository import listar_repuestos


def cargar_csv(ruta: str) -> None:
    validos = []
    errores = []

    with open(ruta, "r", encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)

        for numero, fila in enumerate(lector, start=2):
            try:
                datos = RepuestoCreate(**fila)

                registro = datos.model_dump()
                registro["fecha_ingreso"] = datetime.now()
                registro["fecha_modificado"] = datetime.now()

                validos.append(registro)

            except Exception as error:
                errores.append(f"Fila {numero}: {error}")

    if validos:
        try:
            with Repuesto._meta.database.atomic():
                Repuesto.insert_many(validos).execute()
        except IntegrityError as error:
            errores.append(f"Error al insertar los datos: {error}")

    print(f"\nRepuestos insertados: {len(validos) if not errores or validos else 0}")

    if errores:
        print("\nErrores encontrados:")
        for error in errores:
            print(error)


def exportar_csv() -> None:
    repuestos = listar_repuestos()

    with open("repuestos.csv", "w", encoding="utf-8", newline="") as archivo:
        campos = [
            "id",
            "nombre",
            "marca",
            "modelo_auto",
            "categoria",
            "precio",
            "stock",
            "fecha_ingreso",
            "fecha_modificado"
        ]

        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()

        for repuesto in repuestos:
            escritor.writerow({
                "id": repuesto.id,
                "nombre": repuesto.nombre,
                "marca": repuesto.marca,
                "modelo_auto": repuesto.modelo_auto,
                "categoria": repuesto.categoria,
                "precio": repuesto.precio,
                "stock": repuesto.stock,
                "fecha_ingreso": repuesto.fecha_ingreso.isoformat(),
                "fecha_modificado": repuesto.fecha_modificado.isoformat()
            })

    print("\nArchivo repuestos.csv exportado correctamente.")
