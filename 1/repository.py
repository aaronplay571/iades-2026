from datetime import datetime
from peewee import DoesNotExist
from models import Repuesto
from schemas import RepuestoCreate, RepuestoUpdate


def agregar_repuesto(datos: RepuestoCreate) -> Repuesto:
    return Repuesto.create(**datos.model_dump())


def listar_repuestos() -> list[Repuesto]:
    return list(Repuesto.select())


def buscar_repuesto(texto: str) -> list[Repuesto]:
    consulta = (
        (Repuesto.nombre.contains(texto)) |
        (Repuesto.marca.contains(texto))
    )

    return list(Repuesto.select().where(consulta))


def buscar_por_id(id_repuesto: int) -> Repuesto | None:
    try:
        return Repuesto.get_by_id(id_repuesto)
    except DoesNotExist:
        return None


def actualizar_repuesto(
    id_repuesto: int,
    datos: RepuestoUpdate
) -> bool:

    repuesto = buscar_por_id(id_repuesto)

    if repuesto is None:
        return False

    cambios = datos.model_dump(exclude_unset=True)

    for campo, valor in cambios.items():
        setattr(repuesto, campo, valor)

    repuesto.fecha_modificado = datetime.now()
    repuesto.save()

    return True


def eliminar_repuesto(id_repuesto: int) -> bool:
    repuesto = buscar_por_id(id_repuesto)

    if repuesto is None:
        return False

    repuesto.delete_instance()
    return True
