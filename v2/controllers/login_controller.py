from flask import request, session
from flask_restful import Resource
from v1.schemas.login_schema import loginSchema
from marshmallow import ValidationError


class LoginResource(Resource):
    def __init__(self):
        self.users = {
            "leo": "123"
        }

    def post(self):
        try:
            login_data = loginSchema.load(request.json)
        except ValidationError as err:
            return {"error": err.messages}, 400
        username = login_data["username"]
        if self.users.get(username) == login_data["password"]:
            session["user_id"] = 1
            return {"username": username}, 200
        else:
            return {"error": "Invalid username or password"}, 401
