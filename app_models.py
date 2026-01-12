# app/models.py
# Database models for users, tasks, routines, journal and gratitude entries.
from datetime import datetime
from .extensions import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class User(UserMixin, db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(128), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    tasks = db.relationship("Task", backref="user", lazy="dynamic")
    journals = db.relationship("JournalEntry", backref="user", lazy="dynamic")
    gratitudes = db.relationship("GratitudeEntry", backref="user", lazy="dynamic")
    routines = db.relationship("Routine", backref="user", lazy="dynamic")

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Task(db.Model):
    __tablename__ = "tasks"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    title = db.Column(db.String(255), nullable=False)
    details = db.Column(db.Text, nullable=True)
    date = db.Column(db.Date, nullable=False, index=True)  # date the task belongs to
    completed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Routine(db.Model):
    __tablename__ = "routines"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    date = db.Column(db.Date, nullable=False, index=True)
    period = db.Column(db.String(20), nullable=False)  # morning / afternoon / evening
    content = db.Column(db.Text, nullable=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class JournalEntry(db.Model):
    __tablename__ = "journals"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    date = db.Column(db.Date, nullable=False, index=True)
    content = db.Column(db.Text, nullable=True)  # rich text stored as HTML (sanitized later)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class GratitudeEntry(db.Model):
    __tablename__ = "gratitudes"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    date = db.Column(db.Date, nullable=False, index=True)
    best_thing = db.Column(db.Text, nullable=True)
    gratitude_msg = db.Column(db.Text, nullable=True)
    kindness_act = db.Column(db.Text, nullable=True)
    image_filename = db.Column(db.String(255), nullable=True)  # image filename saved in UPLOAD_FOLDER
    created_at = db.Column(db.DateTime, default=datetime.utcnow)