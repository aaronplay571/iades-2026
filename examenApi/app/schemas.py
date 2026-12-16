
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ArticuloBase(BaseModel):
    model_config = ConfigDict(extra="ignore")

    nombre: str = Field(..., min_length=3, max_length=100)
    descripcion: str = Field(..., min_length=1, max_length=500)
    precio: float = Field(..., gt=0, allow_inf_nan=False)


class ArticuloCreate(ArticuloBase):
    pass


class ArticuloUpdate(ArticuloBase):
    pass


class ArticuloOut(ArticuloBase):
    id: str
    fecha_creacion: datetime
    fecha_modificacion: datetime
    activo: bool
