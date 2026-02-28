from pydantic import BaseModel


class TokenRequestSchema(BaseModel):
    email: str
    role: str
