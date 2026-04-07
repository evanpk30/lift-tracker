from flask import Flask
from flask_smorest import Api

def create_app():
    app = Flask(__name__)

    app.config["API_TITLE"] = "Lift Tracker API"
    app.config["API_VERSION"] = "v1"
    app.config["OPENAPI_VERSION"] = "3.0.3"

    api = Api(app)

    from app.routes.bodyweight import blp
    api.register_blueprint(blp)

    @app.route("/")
    def home():
        return {"message": "Lift Tracker API is running"}

    return app