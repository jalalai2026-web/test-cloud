from flask import Flask, request, jsonify
from flask_jwt_extended import (
    JWTManager, create_access_token,
    jwt_required, get_jwt_identity
)

app = Flask(__name__)

# Secret key (for production, use ENV variable)
app.config["JWT_SECRET_KEY"] = "super-secret-key"

jwt = JWTManager(app)

# Demo user
USER = {
    "username": "admin",
    "password": "1234"
}

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Hello from the cloud ☁️"
    })


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No data provided"}), 400

    if (
        data.get("username") == USER["username"]
        and data.get("password") == USER["password"]
    ):
        token = create_access_token(identity=data["username"])
        return jsonify(access_token=token)

    return jsonify({"error": "Incorrect username or password"}), 401


@app.route("/profile", methods=["GET"])
@jwt_required()
def profile():
    user = get_jwt_identity()
    return jsonify({
        "message": f"Hello {user} 👋"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)