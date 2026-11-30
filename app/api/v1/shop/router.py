from fastapi import APIRouter, Query, Path, HTTPException, status

from typing import Optional

from .schemas import ProductOut, CreateProduct



from .fake_data import fake_products

router = APIRouter(prefix="/shop", tags=["shop"])




@router.get("/products", response_model=list[ProductOut])
def list_products(query: Optional[str] = Query(
    default=None,
    description="search text by title",
    alias="search",
    min_length=3, max_length=50,
    #pattern = dato que debe aceptar o escritura
    
    )):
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
        

@router.post("/products", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def create_product(product: CreateProduct):
    pass
    
    
        