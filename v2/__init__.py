from flask import Blueprint, request, session
from flask_restful import Api
from v2.controllers.user_controller import UserResource
from v2.controllers.login_controller import LoginResource
from v2.controllers.logout_controller import LogoutResource

v2_bp = Blueprint("v2_blueprint", __name__)
api = Api(v2_bp)
api.add_resource(UserResource, "/users", "/users/<int:user_id>")
api.add_resource(LoginResource, "/login")
api.add_resource(LogoutResource, "/logout")

PUBLIC_ENDPOINTS = {"v2_blueprint.loginresource",
                    "v2_blueprint.logoutresource"}


@v2_bp.before_request
def check_login():
    # print(session)
    if request.endpoint in PUBLIC_ENDPOINTS:
        return
    if session.get("user_id") is None:
        return {"error": "Please login before accessing this API."}, 401
