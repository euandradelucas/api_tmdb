from fastapi import FastAPI, HTTPException
from models import PersonResponse
from service import get_trending_people

app = FastAPI()

@app.get("/trending/person/week", response_model=PersonResponse)
def trending_people():
    data = get_trending_people()
    if not data:
        raise HTTPException(status_code=404, detail="Nenhuma trending encontrada")
    return data