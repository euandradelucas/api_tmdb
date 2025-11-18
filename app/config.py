import os 
from dotenv import load_dotenv

# CONFIGURAÇÃO DA CHAMADA DA CHAVE E URL DO TMDB
class Settings:
    TMDB_API_KEY= os.getenv("TMDB_API_KEY") 
    TMDB_API_URL= "https://api.themoviedb.org/3"

settings = Settings()