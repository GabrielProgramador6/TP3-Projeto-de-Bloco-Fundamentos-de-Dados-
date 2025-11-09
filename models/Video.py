from sqlalchemy import Column, Integer, String, Date
from db.database import Base

class Video(Base):
    __tablename__ = "videos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    date = Column(Date)
    quality = Column(String)