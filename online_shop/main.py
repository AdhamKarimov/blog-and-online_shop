from fastapi import FastAPI
from  database import Base ,engine
from products.models import Category, Products, Comments, Orders
from users.models import Users, CodeVerify

Base.metadata.create_all(engine)

app = FastAPI()
@app.get("/")
async def index():
    return {"massage": "Home page"}
