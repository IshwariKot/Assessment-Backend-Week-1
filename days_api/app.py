"""This file defines the API routes."""

# pylint: disable = no-name-in-module

from datetime import datetime, date

from flask import Flask, Response, request, jsonify

from date_functions import (convert_to_datetime, get_day_of_week_on,
                            get_days_between, get_current_age)

app_history = []

app = Flask(__name__)


def error_message(message, status_code):
    return jsonify({"error": message}), status_code


def add_to_history(current_request):
    """Adds a route to the app history."""
    app_history.append({
        "method": current_request.method,
        "at": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "route": current_request.endpoint
    })


def clear_history():
    """Clears the app history."""
    app_history.clear()


@app.get("/")
def index():
    """Returns an API welcome messsage."""
    return jsonify({"message": "Welcome to the Days API."})


@app.post("/between")
def get_dates_between():
    """Returns days between two dates"""
    add_to_history(request)
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return error_message("Missing required data.", 400)
    elif "first" not in data or "last" not in data:
        return error_message("Missing required data.", 400)

    try:
        first = convert_to_datetime(data["first"])
        last = convert_to_datetime(data["last"])
    except (ValueError):
        return error_message("Unable to convert value to datetime.", 400)

    between = get_days_between(first, last)

    return jsonify({"days": between}), 200


@app.post("/weekday")
def get_weekday():
    """Returns the weekday of the given date"""
    add_to_history(request)
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return error_message("Missing required data.", 400)
    elif "date" not in data:
        return error_message("Missing required data.", 400)

    try:
        date = convert_to_datetime(data["date"])
    except (ValueError):
        return error_message("Unable to convert value to datetime.", 400)

    weekday = get_day_of_week_on(date)
    return jsonify({"weekday": weekday}), 200


# Main
if __name__ == "__main__":
    app.config['TESTING'] = True
    app.config['DEBUG'] = True
    app.run(port=8080, debug=True)
