from flask import session
from flask_restful import Resource


class LogoutResource(Resource):

    def post(self):
        session.clear()
        return "", 204
