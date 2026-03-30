# from flask import Blueprint, jsonify, request
# from app.models import Movie
# from app import db
# from flask_jwt_extended import create_access_token
# from app.models import User
# from flask_jwt_extended import jwt_required, get_jwt_identity

# main = Blueprint("main", __name__)

# # GET all movies
# @main.route("/movies", methods=["GET"])
# def get_movies():
#     movies = Movie.query.all()
#     return jsonify([movie.to_dict() for movie in movies])


# # POST new movie (admin feature later)
# @main.route("/movies/<int:id>", methods=["POST","GET"])
# def add_movie():
#     data = request.json

#     movie = Movie(
#         title=data["title"],
#         description=data.get("description"),
#         year=data.get("year"),
#         genre=data.get("genre"),
#         image_url=data.get("image_url")
#     )
# def get_movie(id):
#     movie = Movie.query.get_or_404(id)
#     return movie.to_dict()

#     db.session.add(movie)
#     db.session.commit()

#     return jsonify(movie.to_dict()), 201

#     @main.route("/register", methods=["POST"])
# def register():
#     data = request.json

#     user = User(username=data["username"], role=data.get("role", "user"))
#     user.set_password(data["password"])

#     db.session.add(user)
#     db.session.commit()

#     return {"message": "User created"}, 201

#     @main.route("/login", methods=["POST"])
# def login():
#     data = request.json

#     user = User.query.filter_by(username=data["username"]).first()

#     if user and user.check_password(data["password"]):
#         token = create_access_token(identity={
#             "id": user.id,
#             "role": user.role
#         })
#         return {"access_token": token}

#     return {"message": "Invalid credentials"}, 401

#     @main.route("/movies", methods=["POST"])
# @jwt_required()
# def add_movie():
#     current_user = get_jwt_identity()

#     if current_user["role"] != "admin":
#         return {"message": "Admins only"}, 403

#     data = request.json

#     movie = Movie(
#         title=data["title"],
#         description=data.get("description"),
#         year=data.get("year"),
#         genre=data.get("genre"),
#         image_url=data.get("image_url")
#     )

#     db.session.add(movie)
#     db.session.commit()

#     return movie.to_dict(), 201







from flask import Blueprint, jsonify, request
from app.models import Movie, User
from app import db
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

main = Blueprint("main", __name__)

# --- MOVIE ROUTES ---

@main.route("/movies", methods=["GET"])
def get_movies():
    movies = Movie.query.all()
    return jsonify([movie.to_dict() for movie in movies])

@main.route("/movies/<int:id>", methods=["GET"])
def get_movie(id):
    movie = Movie.query.get_or_404(id)
    return jsonify(movie.to_dict())

@main.route("/movies", methods=["POST"])
@jwt_required()
def add_movie():
    current_user = get_jwt_identity()

    if current_user["role"] != "admin":
        return {"message": "Admins only"}, 403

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

# --- AUTH ROUTES ---

@main.route("/register", methods=["POST"])
def register():
    data = request.json
    user = User(username=data["username"], role=data.get("role", "user"))
    user.set_password(data["password"])

    db.session.add(user)
    db.session.commit()
    return {"message": "User created"}, 201

@main.route("/login", methods=["POST"])
def login():
    data = request.json
    user = User.query.filter_by(username=data["username"]).first()

    if user and user.check_password(data["password"]):
        token = create_access_token(identity={
            "id": user.id,
            "role": user.role
        })
        return {"access_token": token}

    return {"message": "Invalid credentials"}, 401