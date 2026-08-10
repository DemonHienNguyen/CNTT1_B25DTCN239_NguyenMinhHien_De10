from sqlalchemy import Integer, String, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

class TicketModel(Base):
    __tablename__ = "tickets"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    ticket_code: Mapped[str] = mapped_column(String(20), unique=True,  nullable=False)
    seat_number: Mapped[str] = mapped_column(String(10), nullable=False)
    price: Mapped[float] = mapped_column(Float(precision=2), nullable=False)
    movie_id: Mapped[int] = mapped_column(Integer, ForeignKey("movies.id"))
    
    movie = relationship("MovieModel", back_populates="tickets")