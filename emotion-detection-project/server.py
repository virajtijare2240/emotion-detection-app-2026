
"""Flask web application for emotion detection."""

import requests
from flask import Flask, jsonify, render_template, request

from emotion_detection import emotion_detector

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    """Render the application home page."""
    return render_template("index.html")


@app.route("/emotionDetector", methods=["GET"])
def detect_emotion():
    """Analyze text submitted by the browser."""
    text_to_analyze = request.args.get("textToAnalyze", "")

    if not text_to_analyze.strip():
        return (
            "Please enter some text before trying to detect emotions.",
            400,
        )

    try:
        result = emotion_detector(text_to_analyze)
    except requests.exceptions.RequestException:
        return "Watson service is currently unavailable. Please try again.", 503
    except (KeyError, ValueError):
        return "The emotion service returned an unexpected response.", 502

    if result is None:
        return "Unable to analyze the supplied text. Please try again.", 400

    return (
        "For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}.",
        200,
    )


@app.errorhandler(400)
def bad_request(_error):
    """Return a readable message for bad requests."""
    return jsonify(error="Bad request"), 400


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
