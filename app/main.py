from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api import auth, currency, wallets, transfer, users
from app.core.database import engine, Base
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(auth.router)
app.include_router(currency.router)
app.include_router(wallets.router)
app.include_router(transfer.router)
app.include_router(users.router)

@app.get("/health")
def read_root():
    return {"status": "ok"}

@app.get("/echo/{message}")
def echo(message: str):
    return {"message": message}