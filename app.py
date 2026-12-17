import logging
from flask import Flask, jsonify
from flask_cors import CORS

from config import Config
from routes.achievement_routes import achievement_bp
from routes.activity_routes import activity_bp
from routes.auth_routes import auth_bp
from routes.budget_routes import budget_bp
from routes.dashboard_routes import dashboard_bp
from routes.recommendation_routes import recommendation_bp
from services.firebase_service import storage

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(
        app,
        resources={r"/api/*": {"origins": Config.CORS_ORIGINS}},
        supports_credentials=True,
    )

    app.register_blueprint(auth_bp)
    app.register_blueprint(activity_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(budget_bp)
    app.register_blueprint(recommendation_bp)
    app.register_blueprint(achievement_bp)

    @app.get("/api/health")
    def health_check():
        return jsonify({
            "status": "ok",
            "service": "ecotrack-api",
            "storage_mode": storage.mode,
            "groq_configured": bool(Config.GROQ_API_KEY),
            "carbon_interface_configured": bool(Config.CARBON_INTERFACE_API_KEY),
        }), 200

    @app.errorhandler(404)
    def not_found(_err):
        return jsonify({"error": "Endpoint not found."}), 404

    @app.errorhandler(500)
    def server_error(_err):
        return jsonify({"error": "An unexpected internal server error occurred."}), 500

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=Config.PORT, debug=Config.FLASK_ENV == "development")
