from pydantic import BaseModel
from typing import List, Optional

# MODELAGEM DE RETORNO DAS PESSOAS NA API!
class Person(BaseModel):
    adult: bool
    id: int
    name: str
    original_name: str
    media_type: str
    popularity: float
    gender: int
    known_for_department: str
    profile_path: Optional[str]

# MODELAGEM DO MODELO DE RESPOSTA QUE A API VAI RETORNAR!
class PersonResponse(BaseModel):
    page : int
    results : List[Person]
    total_pages : int
    total_results : int