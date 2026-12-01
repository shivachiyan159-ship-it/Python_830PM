
from pydantic import BaseModel  # type: ignore


class User(BaseModel):
    userid: int
    username: str
    address: str
