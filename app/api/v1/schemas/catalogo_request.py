from pydantic import BaseModel

class CatalogoRequest(BaseModel):
    store_id : int
    category: str
    api_url: str