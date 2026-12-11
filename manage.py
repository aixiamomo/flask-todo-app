from flask.cli import FlaskGroup
from flask_migrate import Migrate

from application import create_app
from application.extensions import db


def create_cli_app():
    app = create_app('production')
    Migrate(app, db)
    return app


if __name__ == '__main__':
    FlaskGroup(create_app=create_cli_app)()
