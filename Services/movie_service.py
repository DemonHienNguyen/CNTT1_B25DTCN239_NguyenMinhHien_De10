from sqlalchemy.orm import Session, joinedload
from Models import MovieModel

def delete(db: Session, id: int):
    check_movie_id_exists = db.query(MovieModel).options(joinedload(MovieModel.tickets)).filter(MovieModel.id == id).first()
    if check_movie_id_exists is None:
        return "MOVIE NOT EXISTS"
    if len(check_movie_id_exists.tickets) != 0:
        return False
    db.delete(check_movie_id_exists)
    db.commit()
    return True 