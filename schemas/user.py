from pydantic import BaseModel

class UserBase(BaseModel):
    nim: str
    nama_lengkap: str

class UserCreate(UserBase):
    password: str 

class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True