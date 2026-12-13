from flask import Flask

from application.config import Config


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # importing blueprints
    from application.public.views import public

    # register blueprints
    app.register_blueprint(public)

    return app
