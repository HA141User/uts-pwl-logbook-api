from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import logbook as logbook_model
from models import user as user_model
from schemas import logbook as logbook_schema
from auth.security import get_current_user

router = APIRouter(prefix="/logbooks", tags=["Logbooks"])

@router.post("/{user_id}", response_model=logbook_schema.LogbookResponse, status_code=201)
def create_logbook(
    user_id: int, 
    logbook: logbook_schema.LogbookCreate, 
    db: Session = Depends(get_db),
    current_user: user_model.User = Depends(get_current_user)
):
    db_user = db.query(user_model.User).filter(user_model.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="Mahasiswa tidak ditemukan")

    # Mencegah mahasiswa mengisi logbook untuk mahasiswa lain
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Tidak diizinkan mengisi logbook orang lain")

    new_logbook = logbook_model.Logbook(
        tanggal=logbook.tanggal,
        topik_bahasan=logbook.topik_bahasan,
        catatan_dosen=logbook.catatan_dosen,
        user_id=user_id
    )
    db.add(new_logbook)
    db.commit()
    db.refresh(new_logbook)
    return new_logbook

@router.get("/", response_model=list[logbook_schema.LogbookResponse])
def get_logbooks(db: Session = Depends(get_db)):
    return db.query(logbook_model.Logbook).all()

@router.get("/{id}", response_model=logbook_schema.LogbookResponse)
def get_logbook(id: int, db: Session = Depends(get_db)):
    db_logbook = db.query(logbook_model.Logbook).filter(logbook_model.Logbook.id == id).first()
    if not db_logbook:
        raise HTTPException(status_code=404, detail="Logbook tidak ditemukan")
    return db_logbook

@router.put("/{id}", response_model=logbook_schema.LogbookResponse)
def update_logbook(
    id: int, 
    logbook_update: logbook_schema.LogbookCreate, 
    db: Session = Depends(get_db),
    current_user: user_model.User = Depends(get_current_user)
):
    db_logbook = db.query(logbook_model.Logbook).filter(logbook_model.Logbook.id == id).first()
    if not db_logbook:
        raise HTTPException(status_code=404, detail="Logbook tidak ditemukan")
    
    if db_logbook.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Tidak diizinkan mengubah logbook orang lain")

    db_logbook.tanggal = logbook_update.tanggal
    db_logbook.topik_bahasan = logbook_update.topik_bahasan
    db_logbook.catatan_dosen = logbook_update.catatan_dosen
    db.commit()
    db.refresh(db_logbook)
    return db_logbook

@router.delete("/{id}")
def delete_logbook(
    id: int, 
    db: Session = Depends(get_db),
    current_user: user_model.User = Depends(get_current_user)
):
    db_logbook = db.query(logbook_model.Logbook).filter(logbook_model.Logbook.id == id).first()
    if not db_logbook:
        raise HTTPException(status_code=404, detail="Logbook tidak ditemukan")
        
    if db_logbook.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Tidak diizinkan menghapus logbook orang lain")

    db.delete(db_logbook)
    db.commit()
    return {"detail": "Data logbook berhasil dihapus"}