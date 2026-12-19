
from flask import Flask
from flask_cors import CORS

from routes.auth import auth_bp
from routes.item_routes import item_bp

app = Flask(__name__)

# Session Configuration
app.secret_key = "smart_lost_found_secret_key"

# CORS Configuration
CORS(app, supports_credentials=True)

# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(item_bp)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
