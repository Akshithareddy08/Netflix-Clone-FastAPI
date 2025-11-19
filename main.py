from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.exceptions import HTTPException

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

movies = [
    {
        "id": 1,
        "title": "Salaar",
        "category": "Action/Thriller",
        "year": "2023",
        "poster_url": "/static/posters/salaar.jpg",
        "trailer_url": "https://www.youtube.com/embed/igPWnKtHa5I"
    },
    {
        "id": 2,
        "title": "Stranger Things",
        "category": "Sci-Fi/Thriller",
        "year": "Season 1",
        "poster_url": "/static/posters/stranger.jpg",
        "trailer_url": "https://www.youtube.com/embed/b9EkMc79ZSU"
    },
    {
        "id": 3,
        "title": "Avatar: The Way of Water",
        "category": "Adventure",
        "year": "2022",
        "poster_url": "/static/posters/avatar.jpg",
        "trailer_url": "https://www.youtube.com/embed/d9MyW72ELq0"
    },
    {
        "id": 4,
        "title": "Squid Game",
        "category": "Survival/Drama",
        "year": "2021",
        "poster_url": "/static/posters/squid_game.jpg",
        "trailer_url": "https://www.youtube.com/embed/oqxAJKy0ii4"
    },
    {
        "id": 5,
        "title": "Money Heist",
        "category": "Crime/Thriller",
        "year": "2017",
        "poster_url": "/static/posters/money_heist.webp",
        "trailer_url": "https://www.youtube.com/embed/_InqQJRqGW4"
    },
    {
        "id": 6,
        "title": "Wednesday",
        "category": "Dark Comedy",
        "year": "2022",
        "poster_url": "/static/posters/wednesday.webp",
        "trailer_url": "https://www.youtube.com/embed/Di310WS8zLk"
    },
]


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("home.html", {"request": request, "movies": movies})


@app.get("/watch/{movie_id}")
def watch(movie_id: int, request: Request):
    movie = next((m for m in movies if m["id"] == movie_id), None)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return templates.TemplateResponse("watch.html", {"request": request, "movie": movie})
