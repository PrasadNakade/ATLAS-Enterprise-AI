from pydantic import BaseModel

class Principal(BaseModel):
    tenant: str = "default-tenant"
    subject: str = "demo-user"
    groups: list[str] = ["workspace"]
    admin: bool = True

def principal() -> Principal:
    return Principal()