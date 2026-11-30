from decimal import Decimal
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field

Category = Literal["Electrónica", "Accesorios", "Audio", "Muebles", "Componentes"]


class Base(BaseModel):
    pass

from datetime import datetime


class ProductOut(Base):
    id: int
    name: str
    description: str
    price: float
    category: str

    model_config = ConfigDict(from_attributes=True)


class CreateProduct(Base):
    name: str = Field(
        ...,
        min_length=3,
        max_length=100,
        description="Nombre del producto (min 3 caracteres, max 100)",
        examples=["Mi primer producto"]
    )

    description: Optional[str] = Field(
        default="Contenido no disponible",
        min_length=10,
        max_length=300,
        description="Descripción del producto (min 10 caracteres, max 300)",
        examples=["Este contenido es valido por que tiene mas de 10 caracteres y menos de 300"]
    )

    price: Decimal = Field(
        ...,
        gt=0,
        le=999999.99,
        max_digits=8,
        decimal_places=2,
        description="Precio mayor a 0, máximo 999999.99, con 2 decimales",
        examples=[549.99]
    )

    category: Category = Field(
        ...,
        description="Categoría del producto",
        examples=["Electrónica"]
    )

    model_config = ConfigDict(
        str_strip_whitespace=True,  # "  Mouse  " -> "Mouse" (antes de contar la longitud)
        extra="forbid",             # si mandan un campo que no existe, da error 422
    )

    is_active: bool = True
    
    create_at: datetime = datetime.now().isoformat(timespec="seconds")