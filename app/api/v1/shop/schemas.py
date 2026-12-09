from datetime import datetime
from decimal import Decimal
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field

Category = Literal["Electrónica", "Accesorios", "Audio", "Muebles", "Componentes"]


class Base(BaseModel):
    pass


class ProductOut(Base):
    id: int
    name: str
    description: str
    price: float
    category: str
    is_active: bool
    created_at: datetime

class ModifiedProduct(Base):
    name: str = Field(..., min_length=3, max_length=100, examples=["Mouse Logitech G203"])
    description: str = Field(..., min_length=10, max_length=300, examples=["Mouse gamer RGB con 8000 DPI"])
    price: Decimal = Field(..., gt=0, le=999999.99, max_digits=8, decimal_places=2, examples=[29.90])
    category: Category = Field(..., examples=["Accesorios"])

    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

class PatchProduct(Base):
    name: Optional[str] = Field(None, min_length=3, max_length=100)
    description: Optional[str] = Field(None, min_length=10, max_length=300)
    price: Optional[Decimal] = Field(None, gt=0, le=999999.99, max_digits=8, decimal_places=2)
    category: Optional[Category] = None

    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    


    
class CreateProduct(Base):
    name: str = Field(
        ...,
        min_length=3,
        max_length=100,
        description="Nombre del producto (min 3 caracteres, max 100)",
        examples=["Mi primer producto"]
    )

    description: str = Field(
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

    is_active: bool = True

    # created_at NO va aquí: la fecha la pone el servidor en el router, no el cliente

    model_config = ConfigDict(
        str_strip_whitespace=True,  # "  Mouse  " -> "Mouse" (antes de contar la longitud)
        extra="forbid",             # si mandan un campo que no existe, da error 422
    )

   