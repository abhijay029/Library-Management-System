from pydantic import BaseModel

class BookRequest(BaseModel):
    name: str
    genre: str
    price: int
    author: str

class PatchBook(BaseModel):
    name: str = None
    genre: str = None
    price: int = None
    author: str = None