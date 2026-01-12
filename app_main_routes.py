# app/main/routes.py
from flask import render_template
from flask_login import login_required, current_user
from . import main_bp
from ..models import Task, Routine, JournalEntry, GratitudeEntry
from ..extensions import db

@main_bp.route("/")
def index():
    """Public home page with simple info or dashboard if logged in."""
    if current_user.is_authenticated:
        return render_template("index.html")
    return render_template("index.html")

# Future routes such as dashboard, tasks, routines, journal, calendar will be added here.