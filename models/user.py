from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    nim = Column(String, unique=True, index=True)
    nama_lengkap = Column(String)
    password_hash = Column(String)

    logbooks = relationship("Logbook", back_populates="owner")