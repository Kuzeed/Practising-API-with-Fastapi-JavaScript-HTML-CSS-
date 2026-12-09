from datetime import datetime
from itertools import count
from typing import Optional

from fastapi import APIRouter, Query, Path, HTTPException, status, Depends

from .schemas import ProductOut, CreateProduct, ModifiedProduct, PatchProduct

from .fake_data import fake_products

from sqlalchemy.orm import Session
from app.core.db import get_db

router = APIRouter(prefix="/shop", tags=["shop"])

# Contador de ids: empieza después del id más alto y solo avanza, nunca retrocede.
# Así, aunque se borre un producto, su id no se vuelve a usar.
_id_counter = count(start=max((p["id"] for p in fake_products), default=0) + 1)

@router.get("/products", response_model=list[ProductOut])
def list_products(query: Optional[str] = Query(
    default=None,
    description="search text by title",
    alias="search",
    min_length=3, max_length=50,
    #pattern = dato que debe aceptar o escritura
    
    ), db: Session = Depends(get_db)):
    if query:
        query = query.strip().lower()
        return [p for p in fake_products if query in p["name"].lower()]
    return fake_products


@router.get("/products/{product_id}", response_model=ProductOut)
def get_product(product_id: int = Path(
    ...,
    ge=1,
    title="Producto ID",
    description="Producto Identificator, Greater than or equal to 1",
    examples=[1]
)):
    for product in fake_products:
        if product_id == product["id"]:
            return product
    raise HTTPException(status_code=404, detail="Producto no encontrado")
        

@router.post("/products", response_model=ProductOut, status_code=status.HTTP_201_CREATED, response_description="Producto creado con exito")
def create_product(product: CreateProduct):
    
    new_id = next(_id_counter)
    new_product = {
        "id": new_id,
        "name": product.name,
        "description": product.description,
        "price": float(product.price),
        "category": product.category,
        "is_active": product.is_active,
        "created_at": datetime.now().isoformat(timespec="seconds"),  # se calcula en cada petición
    }

    fake_products.append(new_product)
    return new_product

@router.put("/products/{product_id}", response_model=ProductOut, status_code=status.HTTP_200_OK)
def modified_product(item: ModifiedProduct, product_id: int = Path(...,
                                            ge=1,
                                            title="Producto ID",
                                            description="Producto Identificator, Greater than or equal to 1",
                                            examples=[1])):
    # 1. Buscar el producto por su id
    for product in fake_products:
        if product["id"] == product_id:
            product["name"] = item.name
            product["description"] = item.description
            product["price"] = float(item.price)
            product["category"] = item.category
            return product

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")


@router.patch("/products/{product_id}", response_model=ProductOut)
def patch_product(item: PatchProduct, product_id: int = Path(..., ge=1)):
    for product in fake_products:
        if product["id"] == product_id:
            changes = item.model_dump(exclude_unset=True, exclude_none=True)
            if "price" in changes:
                changes["price"] = float(changes["price"])
            product.update(changes)
            return product
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")

@router.delete("/products/{product_id}", status_code=status.HTTP_200_OK)
def delete_product(product_id: int = Path(...,
                                          ge=1,
                                          title="Producto ID",
                                          description="Producto Identificator, Greater than or equal to 1",
                                          examples=[1])):
    for product in fake_products:
        if product["id"] == product_id:
            fake_products.remove(product)
            return {"message": "producto eliminado con exito!",
                    "product": product}

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")


