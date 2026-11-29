from flask import Flask


def create_app(config: dict | None = None) -> Flask:
    """Фабрика застосунку: зручно для тестів і для gunicorn."""
    app = Flask(__name__)
    if config:
        app.config.update(config)

    from .routes import bp
    app.register_blueprint(bp)
    return app
