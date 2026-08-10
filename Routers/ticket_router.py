from fastapi import APIRouter, status, HTTPException
from database import DataBase
from Schemas import TicketCreate, TicketResponse
from Response import StandardResponse
from Services import post_a_ticket, get_all
router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"]
)

@router.post("/", response_model=StandardResponse[TicketResponse], status_code=status.HTTP_201_CREATED)
def create_a_new_ticket(db: DataBase, data_in: TicketCreate):
    check = post_a_ticket(db, data_in)
    if check == "DUPLICATE TICKET_CODE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "message": "Mã vé này đã tồn tại !",
                "error": "This ticketcode is exists !"
            }
        )
    if check == "NOT EXISTS MOVIE_ID":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Phim không tồn tại",
                "error": "The Movie Not Exists"
            }
        )
    return StandardResponse(
        statusCode=status.HTTP_201_CREATED,
        error=None,
        message="Tạo vé thành công !",
        data= check
    )

@router.get("/", response_model=StandardResponse[list[TicketResponse]], status_code=status.HTTP_200_OK)
def get_all_ticket(db: DataBase):
    check = get_all(db)
    return StandardResponse(
        statusCode=status.HTTP_200_OK,
        data=check,
        message="Lấy danh sách vé thành công",
        error=None
    )
    