from fastapi import FastAPI
from dotenv import load_dotenv
from app.core.db import Base, engine
from app import models
from app.api.v1.shop.router import router as ShopRouter


def create_app():
    app = FastAPI(title="Practica API")
    load_dotenv()

    Base.metadata.create_all(bind=engine)


    app.include_router(ShopRouter)
    
    return app


app = create_app()






