from flask import Flask
from flask_jwt_extended import JWTManager

from api.auth import auth_bp
from api.profile import profile_bp

app = Flask(__name__)


# Configuración JWT
app.config["JWT_SECRET_KEY"] = "sonartech-secret-key"


jwt = JWTManager(app)


# Blueprints
app.register_blueprint(
    auth_bp,
    url_prefix="/api"
)

app.register_blueprint(
    profile_bp, 
    url_prefix="/api"
)


@app.route("/")
def home():

    return {
        "application": "SonarTech API",
        "version": "1.0"
    }


if __name__ == "__main__":
    app.run(debug=True)
