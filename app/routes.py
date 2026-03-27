from flask import Blueprint, jsonify, request
from app.models import Movie
from app import db

main = Blueprint("main", __name__)

# GET all movies
@main.route("/movies", methods=["GET"])
def get_movies():
    movies = Movie.query.all()
    return jsonify([movie.to_dict() for movie in movies])


# POST new movie (admin feature later)
@main.route("/movies/<int:id>", methods=["POST","GET"])
def add_movie():
    data = request.json

    movie = Movie(
        title=data["title"],
        description=data.get("description"),
        year=data.get("year"),
        genre=data.get("genre"),
        image_url=data.get("image_url")
    )
def get_movie(id):
    movie = Movie.query.get_or_404(id)
    return movie.to_dict()

    db.session.add(movie)
    db.session.commit()

    return jsonify(movie.to_dict()), 201