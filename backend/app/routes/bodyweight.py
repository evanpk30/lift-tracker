from flask_smorest import Blueprint
from flask import request

blp = Blueprint("bodyweight", "bodyweight", url_prefix="/bodyweight")

@blp.route("/", methods=["POST"])
def log_weight():
    data = request.get_json()
    return {"received": data}