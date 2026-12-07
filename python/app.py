import json
from pathlib import Path

import requests
from flask import Flask, jsonify, render_template

from .train_service import Train, TrainServiceConfigurationError


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_ROOT / "data" / "app-config.json"

with CONFIG_PATH.open("r", encoding="utf-8") as config_file:
    CONFIG = json.load(config_file)

app = Flask(
    __name__,
    template_folder=str(PROJECT_ROOT / "templates"),
    static_folder=str(PROJECT_ROOT / "static"),
)
app.config["JSON_SORT_KEYS"] = False


@app.get("/")
def index():
    return render_template("index.html", default_train=CONFIG["default_train_number"])


@app.get("/api/train/<train_number>")
def train_api(train_number):
    if not train_number.isdigit():
        return jsonify(error="Please enter a valid numeric train number."), 400

    try:
        return jsonify(
            Train(
                train_number,
                timeout=CONFIG["request_timeout_seconds"],
            ).get_train_details()
        )
    except TrainServiceConfigurationError as exc:
        return jsonify(error=str(exc)), 503
    except LookupError as exc:
        return jsonify(error=str(exc)), 404
    except requests.Timeout:
        return jsonify(error="The train service timed out. Please try again."), 504
    except requests.ConnectionError:
        return jsonify(error="Could not connect to the train service."), 502
    except requests.RequestException as exc:
        app.logger.error("Train API request failed: %s", exc)
        return jsonify(error="The train service is currently unavailable."), 502
    except (KeyError, TypeError, ValueError):
        app.logger.exception("Unexpected train API response")
        return jsonify(error="The train service returned an unexpected response."), 502



