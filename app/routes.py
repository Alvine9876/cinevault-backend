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
@main.route("/movies", methods=["POST"])
def add_movie():
    data = request.json

    movie = Movie(
        title=data["title"],
        description=data.get("description"),
        year=data.get("year"),
        genre=data.get("genre"),
        image_url=data.get("image_url")
    )

    db.session.add(movie)
    db.session.commit()

    return jsonify(movie.to_dict()), 201