"""This file defines the API routes."""

# pylint: disable = no-name-in-module

from datetime import datetime

from flask import Flask, request, jsonify

from date_functions import (convert_to_datetime, get_day_of_week_on,
                            get_days_between, get_current_age)

app_history = []

app = Flask(__name__)


def error_message(message, status_code):
    """Abstracted error message"""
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
def between():
    """Returns days between two dates"""
    add_to_history(request)
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return error_message("Missing required data.", 400)
    if "first" not in data or "last" not in data:
        return error_message("Missing required data.", 400)

    try:
        first = convert_to_datetime(data["first"])
        last = convert_to_datetime(data["last"])
    except ValueError:
        return error_message("Unable to convert value to datetime.", 400)
    days_between = get_days_between(first, last)

    return jsonify({"days": days_between}), 200


@app.post("/weekday")
def weekday():
    """Returns the weekday of the given date"""
    add_to_history(request)
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return error_message("Missing required data.", 400)
    if "date" not in data:
        return error_message("Missing required data.", 400)

    try:
        date = convert_to_datetime(data["date"])
    except ValueError:
        return error_message("Unable to convert value to datetime.", 400)

    date_weekday = get_day_of_week_on(date)
    return jsonify({"weekday": date_weekday}), 200


@app.get("/history")
def history():
    """Return API request history"""
    number = request.args.get("number", 5)
    try:
        number = int(number)
    except ValueError:
        return error_message("Number must be an integer between 1 and 20.", 400)
    if 1 <= number <= 20:
        add_to_history(request)
        history_records = app_history[::-1][:number]
        return jsonify(history_records), 200
    return error_message("Number must be an integer between 1 and 20.", 400)


@app.delete("/history")
def delete_history():
    """Delete requests from history"""
    clear_history()
    return jsonify({"status": "History cleared"}), 200


@app.get("/current_age")
def current_age():
    """Returns current age, given a birthdate"""
    birthdate = request.args.get("date")
    if birthdate is None:
        return error_message("Date parameter is required.", 400)
    try:
        age = get_current_age(birthdate)
    except TypeError:
        return error_message("Value for date parameter is invalid.", 400)
    return jsonify({"current_age": age}), 200


# Main
if __name__ == "__main__":
    app.config['TESTING'] = True
    app.config['DEBUG'] = True
    app.run(port=8080, debug=True)
