from flask import Flask, jsonify, render_template
from routes import api
import logging
import os
from datetime import datetime


# =========================================================
# CONFIGURATION (PRODUCTION STYLE)
# =========================================================
class Config:
    HOST = os.getenv("HOST", "127.0.0.1")
    PORT = int(os.getenv("PORT", 5000))
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"


# =========================================================
# LOGGING SETUP
# =========================================================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("AI-Linux-Monitor")


# =========================================================
# FLASK APP INITIALIZATION
# =========================================================
app = Flask(__name__)

# Register API routes
app.register_blueprint(api, url_prefix="/api")


# =========================================================
# API HEALTH CHECK (ROOT)
# =========================================================
@app.route("/")
def home():
    return render_template("index.html")

# =========================================================
# ERROR HANDLING (CLEAN + PROFESSIONAL)
# =========================================================
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "success": False,
        "error": {
            "code": 404,
            "message": "Endpoint not found"
        },
        "hint": "Check /api for available endpoints"
    }), 404


@app.errorhandler(500)
def server_error(error):
    logger.exception("Unhandled server error occurred")
    return jsonify({
        "success": False,
        "error": {
            "code": 500,
            "message": "Internal server error"
        }
    }), 500


# =========================================================
# SERVER STARTUP BANNER (IMPACT LOOK)
# =========================================================
def print_banner():
    banner = f"""
==================================================
🚀 AI LINUX SYSTEM MONITOR
==================================================
🌐 Server   : http://{Config.HOST}:{Config.PORT}
📡 API Base : /api
⚙️  Debug   : {Config.DEBUG}
🕒 Started  : {datetime.utcnow().isoformat()}
==================================================
"""
    print(banner)


# =========================================================
# RUN SERVER
# =========================================================
if __name__ == "__main__":
    print_banner()

    logger.info("System Monitor starting...")

    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG
    )




