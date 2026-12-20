import os
import sqlite3

from datetime import datetime, timezone, timedelta
from functools import wraps

from flask import (
    Flask, render_template, request,
    redirect, url_for, session
)

app = Flask(__name__)

# For local development. Change these before deployment.
app.secret_key = os.environ.get(
    "SECRET_KEY", "replace-this-development-secret"
)

ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "Admin@123")

DATABASE = "medical_camp.db"

# Indian Standard Time (UTC + 5 hours 30 minutes)
IST = timezone(timedelta(hours=5, minutes=30))


# ---------------- DATABASE CONNECTION ----------------

def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS participants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            contact TEXT NOT NULL,
            camp TEXT NOT NULL,
            registered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


# ---------------- DATE AND TIME CONVERSION ----------------

def convert_to_ist(timestamp):
    """
    SQLite CURRENT_TIMESTAMP is stored in UTC.
    Convert it to Indian Standard Time for display.
    """

    if not timestamp:
        return "Not Available"

    try:
        if isinstance(timestamp, str):
            registered_time = datetime.fromisoformat(timestamp)
        else:
            registered_time = timestamp

        # SQLite timestamps generally have no timezone information.
        # Treat those timestamps as UTC.
        if registered_time.tzinfo is None:
            registered_time = registered_time.replace(
                tzinfo=timezone.utc
            )

        ist_time = registered_time.astimezone(IST)

        return ist_time.strftime("%d %B %Y, %I:%M:%S %p IST")

    except (ValueError, TypeError):
        return str(timestamp)


# ---------------- PUBLIC PAGES ----------------

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/camps")
def camps():
    return render_template("camps.html")


@app.route("/registration", methods=["GET", "POST"])
def registration():

    success = False
    error = ""
    form_data = {}

    camp_options = [
        "Community Health Checkup Camp",
        "Heart Health Awareness Camp",
        "Free Eye Checkup Camp",
        "Dental Awareness Camp"
    ]

    if request.method == "POST":

        form_data = {
            "name": request.form.get("name", "").strip(),
            "age": request.form.get("age", "").strip(),
            "contact": request.form.get("contact", "").strip(),
            "camp": request.form.get("camp", "").strip()
        }

        if not all(form_data.values()):
            error = "Please fill in all the required fields."

        elif (
            not form_data["age"].isdigit()
            or not 1 <= int(form_data["age"]) <= 120
        ):
            error = "Please enter a valid age between 1 and 120."

        elif (
            not form_data["contact"].isdigit()
            or len(form_data["contact"]) != 10
        ):
            error = "Please enter a valid 10-digit contact number."

        elif form_data["camp"] not in camp_options:
            error = "Please select a valid medical camp."

        else:
            connection = None

            try:
                connection = get_db_connection()

                connection.execute("""
                    INSERT INTO participants
                    (name, age, contact, camp)
                    VALUES (?, ?, ?, ?)
                """, (
                    form_data["name"],
                    int(form_data["age"]),
                    form_data["contact"],
                    form_data["camp"]
                ))

                connection.commit()
                success = True

            except sqlite3.Error:
                error = (
                    "Registration could not be saved. "
                    "Please try again."
                )

            finally:
                if connection:
                    connection.close()

    return render_template(
        "registration.html",
        success=success,
        error=error,
        form_data=form_data,
        camp_options=camp_options
    )


@app.route("/contact")
def contact():
    return render_template("contact.html")


# ---------------- ADMIN LOGIN ----------------

def admin_required(function):
    @wraps(function)
    def decorated_function(*args, **kwargs):

        if not session.get("admin_logged_in"):
            return redirect(url_for("admin_login"))

        return function(*args, **kwargs)

    return decorated_function


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    error = ""

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if (
            username == ADMIN_USERNAME
            and password == ADMIN_PASSWORD
        ):
            session["admin_logged_in"] = True
            return redirect(url_for("admin_dashboard"))

        error = "Invalid username or password."

    return render_template("admin_login.html", error=error)


# ---------------- ADMIN DASHBOARD ----------------

@app.route("/admin/dashboard")
@admin_required
def admin_dashboard():

    connection = None

    try:
        connection = get_db_connection()

        records = connection.execute("""
            SELECT * FROM participants
            ORDER BY id ASC
        """).fetchall()

        # Convert SQLite records into dictionaries.
        # Display registration timestamps in IST.
        participants = []

        for record in records:

            participant = dict(record)

            participant["registered_at"] = convert_to_ist(
                participant["registered_at"]
            )

            participants.append(participant)

        return render_template(
            "admin_dashboard.html",
            participants=participants
        )

    except sqlite3.Error:
        return "Unable to retrieve registration records.", 500

    finally:
        if connection:
            connection.close()


# ---------------- ADMIN LOGOUT ----------------

@app.route("/admin/logout")
@admin_required
def admin_logout():

    session.pop("admin_logged_in", None)

    return redirect(url_for("admin_login"))


# ---------------- ERROR HANDLING ----------------

@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)