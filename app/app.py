from fastapi import FastAPI
from app.api.v1.shop.router import router as ShopRouter



def create_app():
    app = FastAPI(title="Practica API")

    
    app.include_router(ShopRouter)
    
    return app


app = create_app()




