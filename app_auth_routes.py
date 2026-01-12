# app/auth/routes.py
from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required
from . import auth_bp
from .forms import SignupForm, LoginForm
from ..extensions import db
from ..models import User
from werkzeug.urls import url_parse

@auth_bp.route("/signup", methods=["GET", "POST"])
def signup():
    """User signup: create account with email and password."""
    form = SignupForm()
    if form.validate_on_submit():
        # Ensure unique email
        existing = User.query.filter_by(email=form.email.data.lower()).first()
        if existing:
            flash("Email already registered. Please log in.", "warning")
            return redirect(url_for("auth.login"))
        user = User(email=form.email.data.lower())
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash("Account created. Please log in.", "success")
        return redirect(url_for("auth.login"))
    return render_template("signup.html", form=form)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Login existing user."""
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data.lower()).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            flash("Logged in successfully.", "success")
            next_page = request.args.get("next")
            # Ensure next is safe
            if not next_page or url_parse(next_page).netloc != "":
                next_page = url_for("main.index")
            return redirect(next_page)
        flash("Invalid email or password.", "danger")
    return render_template("login.html", form=form)

@auth_bp.route("/logout")
@login_required
def logout():
    """Log the user out."""
    logout_user()
    flash("You are logged out.", "info")
    return redirect(url_for("main.index"))