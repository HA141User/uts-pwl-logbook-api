from pydantic import BaseModel

class LogbookBase(BaseModel):
    tanggal: str
    topik_bahasan: str
    catatan_dosen: str

class LogbookCreate(LogbookBase):
    pass

class LogbookResponse(LogbookBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True