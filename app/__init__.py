from flask import Flask   # <-- ADD THIS

def create_app():
    app = Flask(__name__)
    app.secret_key = "secret123"

    from .routes import main
    app.register_blueprint(main)

    return app
