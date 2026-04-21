from fastapi import FastAPI
from database import engine, Base
from models import user, logbook
from routers import user as user_router, logbook as logbook_router
from routers import auth as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Manajemen Logbook Bimbingan Skripsi",
    description="Proyek UTS PWL B - H071241055",
    version="1.0.0"
)

app.include_router(auth_router.router)
app.include_router(user_router.router)
app.include_router(logbook_router.router)

@app.get("/")
def read_root():
    return {"message": "Selamat datang di API Logbook Bimbingan. Buka /docs untuk dokumentasi."}