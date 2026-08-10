from sqlalchemy.orm import Session, joinedload
from Schemas import TicketCreate
from collections.abc import Callable
from Models import MovieModel, TicketModel

find_a_movie_by_id:Callable[[Session, int], MovieModel | None] = lambda the_data, movie_id: the_data.query(MovieModel).filter(MovieModel.id == movie_id).first()

find_ticket_by_ticket_code:Callable[[Session, str], TicketModel | None] = lambda the_data, ticket_code: the_data.query(TicketModel).filter(TicketModel.ticket_code == ticket_code).first()

def post_a_ticket(db: Session, data_in: TicketCreate):
    check_movie_exsist = find_a_movie_by_id(db, data_in.movie_id)
    check_duplicate_ticket_code = find_ticket_by_ticket_code(db, data_in.ticket_code)
    if check_movie_exsist is None:
        return "NOT EXISTS MOVIE_ID"
    if check_duplicate_ticket_code:
        return "DUPLICATE TICKET_CODE"
    new_data = TicketModel(
        ticket_code = data_in.ticket_code,
        seat_number = data_in.seat_number,
        price = data_in.price,
        movie_id = data_in.movie_id
    )
    
    db.add(new_data)
    db.commit()
    db.refresh(new_data)
    return new_data

def get_all(db: Session):
    return db.query(TicketModel).options(joinedload(TicketModel.movie)).all()
