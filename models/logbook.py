from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Logbook(Base):
    __tablename__ = "logbooks"

    id = Column(Integer, primary_key=True, index=True)
    tanggal = Column(String)
    topik_bahasan = Column(String)
    catatan_dosen = Column(String)
    
    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="logbooks")