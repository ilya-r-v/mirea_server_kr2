from fastapi import FastAPI
from app.routers import user, product, auth_simple, auth_signed, auth_dynamic, headers

app = FastAPI(title="Контрольная работа №2")

app.include_router(user.router)
app.include_router(product.router)
app.include_router(auth_simple.router)
app.include_router(auth_signed.router)
app.include_router(auth_dynamic.router)
app.include_router(headers.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)