from fastapi import APIRouter
from data import movies

router = APIRouter()


@router.get('/')
def home():
    return {"message": "status connected"}


@router.get('/movies')
def get_all_movies():
    return {"list movies": movies}
