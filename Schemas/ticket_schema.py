from pydantic import BaseModel, Field, ConfigDict

class TicketCreate(BaseModel):
    ticket_code: str = Field(..., min_length=6, max_length=20, examples=["TCK001"])
    seat_number: str = Field(..., min_length=2, max_length=10, examples=["SE002"])
    price: float = Field(..., gt=0, examples=[200000])
    movie_id: int = Field(..., examples=[1])

class MovieResponse(BaseModel):
    id: int 
    name: str 
    director: str 
    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True,
        extra="forbid"
    )
    

class TicketResponse(BaseModel):
    id: int 
    ticket_code: str
    seat_number: str 
    price: float 
    movie: MovieResponse
    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True,
        extra="forbid"
    )
    