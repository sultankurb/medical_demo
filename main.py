from fastapi import FastAPI
from src.router.router import router as patient_router

app = FastAPI()
app.include_router(patient_router)
