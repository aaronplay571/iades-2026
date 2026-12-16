from pydantic import BaseModel, Field


class RepuestoCreate(BaseModel):
    nombre: str = Field(min_length=1)
    marca: str = Field(min_length=1)
    modelo_auto: str = Field(min_length=1)
    categoria: str = Field(min_length=1)
    precio: float = Field(gt=0)
    stock: int = Field(ge=0)


class RepuestoUpdate(BaseModel):
    precio: float | None = Field(default=None, gt=0)
    stock: int | None = Field(default=None, ge=0)
