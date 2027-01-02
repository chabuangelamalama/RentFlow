from fastapi import FastAPI
from app.api import auth, properties

app = FastAPI(title="RentFlow")
app.include_router(auth.router)
app.include_router(properties.router)
