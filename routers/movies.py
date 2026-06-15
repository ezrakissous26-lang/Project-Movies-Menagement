from fastapi import APIRouter, HTTPException, Body
from data import movies

router = APIRouter()


@router.get('/')
def home():
    return {"message": "status connected"}


@router.get('/movies')
def get_all_movies():
    return {"list movies": movies}


@router.get('/movies/count')
def total_movies():
    total = len(movies)
    return {"count": total}


@router.get('/movies/search/genre')
def get_by_genre(genre: str):
    list_by_genre = []
    for item in movies:
        if genre == item["genre"]:
            list_by_genre.append(item)
    if len(list_by_genre) == 0:
        raise HTTPException(status_code=404, detail="genre not found")
    return {"message": f"movie by {genre}: {list_by_genre}"}


@router.get('/movies/search/year')
def get_by_year(year: int):
    list_by_year = []
    for item in movies:
        if year == item["year"]:
            list_by_year.append(item)
    if len(list_by_year) == 0:
        raise HTTPException(status_code=404, detail="year not found")
    return {"message": f"movie in {year}: {list_by_year}"}


@router.get('/movies/{movie_id}')
def get_movie_by_id(movie_id: int):
    for item in movies:
        if item["id"] == movie_id:
            return {f"movie {movie_id}": item}
    raise HTTPException(status_code=404, detail="movie not found")


@router.post('/movies')
def create_movie(data: dict = Body(...)):
    for item in movies:
        if item["id"] == data["id"]:
            raise HTTPException(status_code=400, detail="id already inside")
    movies.append(data)
    return {"message": "new movie added successfully"}


@router.delete('/movies/{movie_id}')
def delete_by_id(movie_id: int):
    for item in movies:
        if item["id"] == movie_id:
            movies.remove(item)
            return {"message": "deleted successfully"}
    raise HTTPException(status_code=404, detail="id not found")


@router.put('/movies/{movie_id}')
def update_movie(movie_id: int, data: dict = Body(...)):
    for item in movies:
        if item["id"] == movie_id:
            item.update(data)
            return {"message": f"successfully updated wit {data}"}
    raise HTTPException(status_code=404, detail="id not found")


@router.delete('/movies')
def delete_all():
    movies.clear()
    return {"message": "all movies deleted"}
