from fastapi import APIRouter, status, HTTPException
from database import DataBase
from Schemas import TicketCreate, TicketResponse
from Response import StandardResponse
from Services import delete
router = APIRouter(
    prefix="/movies",
    tags=["Movies"]
)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_a_movie(db:DataBase, id: int):
    check  = delete(db, id)
    if check == "MOVIE NOT EXISTS":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Mã phim không tồn tại !",
                "error": "Movie Not Exists"
            }
        )
    if not check:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "message": "Không thể xóa vì có vé phim này",
                "error": "Movie have ticket"
            }
        )
