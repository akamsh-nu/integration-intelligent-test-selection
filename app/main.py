from fastapi import FastAPI
from app.routes import users, payments

app = FastAPI(title="Mock Backend API")

app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(payments.router, prefix="/payments", tags=["Payments"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Mock Backend API"}
