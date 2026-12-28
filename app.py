"""Small Flask app used in the CI/CD with GitHub Actions course."""

import os

from flask import Flask, jsonify

app = Flask(__name__)

APP_VERSION = os.environ.get("APP_VERSION", "dev")


def add(a, b):
    """Return the sum of two numbers (used to demo unit tests)."""
    return a + b


@app.route("/")
def home():
    return jsonify(message="Hello from GitHub Actions CI/CD!", version=APP_VERSION)


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
