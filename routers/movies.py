from fastapi import APIRouter, HTTPException
from data import movies

router = APIRouter()


@router.get('/')
def home():
    return {"message": "status connected"}


@router.get('/movies')
def get_all_movies():
    return {"list movies": movies}


@router.get('/movies/{movie_id}')
def get_movie_by_id(movie_id: int):
    for item in movies:
        if item["id"] == movie_id:
            return {f"movie {movie_id}": item}
    raise HTTPException(status_code=404, detail="movie not found")
