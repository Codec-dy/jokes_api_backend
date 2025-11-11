#!/usr/bin/env python3
"""
jokes api

@author:
@version: 2025.11
"""

import pathlib
import tomllib

from flask import Flask
from flask_cors import CORS

from .logic import Joker


def create_app() -> Flask:
    from .routes import main
    from .models import Joke

    this_app = Flask(__name__)
    
    # TODO: Implement this function
    CORS(this_app)
    this_dir = pathlib.Path(__file__).parent
    # dotenv.load_dotenv(this_dir / pathlib.Path(".flaskenv"))
    this_app.config.from_prefixed_env()
    this_app.config["LANGUAGES"] = tomllib.loads((this_dir / pathlib.Path("../config.toml")).read_text())
    this_app.config["CATEGORIES"] = {"all": "All Categories", "neutral": "Neutral", "chuck": "Chuck Norris"}
    this_app.config["JOKES"] = Joker().init_dataset()

    this_app.register_blueprint(main)
    return this_app
