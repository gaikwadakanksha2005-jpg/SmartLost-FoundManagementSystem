
from flask import Flask
from flask_cors import CORS

from routes.auth import auth_bp
from routes.item_routes import item_bp
from routes.claim_routes import claim_bp
from routes.admin_routes import admin_bp
from routes.matches_routes import matches_bp
from routes.notification_routes import notification_bp
from routes.qr_routes import qr_bp
from routes.item_status_routes import item_status_bp

app = Flask(__name__)

# SESSION CONFIGURATION
app.secret_key = "smart_lost_found_secret_key"

app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['SESSION_COOKIE_SECURE'] = False

# CORS CONFIGURATION
CORS(
    app,
    supports_credentials=True,
    origins=[
        "http://127.0.0.1:5500"
    ]
)

# REGISTER BLUEPRINTS
app.register_blueprint(auth_bp)
app.register_blueprint(item_bp)
app.register_blueprint(claim_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(matches_bp)
app.register_blueprint(notification_bp)
app.register_blueprint(qr_bp)
app.register_blueprint(item_status_bp)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
