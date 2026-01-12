# MyProject — Daily Productivity, Mindfulness & Gratitude App (Starter)

This repository is a Flask-based web app for daily productivity, mindfulness, gratitude, and journaling.

What's in this initial commit:
- App factory pattern with Blueprints (auth, main)
- SQLAlchemy setup and starter models
- Simple authentication (email/password) using Flask-Login and hashed passwords
- Starter templates and CSS with a calm minimal UI
- File upload folder scaffold (for future image uploads)

Run locally (quick start):
1. Create and activate a virtualenv:
   - python -m venv venv
   - source venv/bin/activate  (macOS / Linux) or venv\Scripts\activate (Windows)
2. Install dependencies:
   - pip install -r requirements.txt
3. Create a `.env` file (see `.env.example`) or set environment variables:
   - FLASK_APP=run.py
   - FLASK_ENV=development
4. Initialize the database:
   - from terminal: python
       >>> from app import create_app, db
       >>> app = create_app()
       >>> app.app_context().push()
       >>> db.create_all()
       >>> exit()
   (or later use Flask-Migrate)
5. Run:
   - python run.py
6. Open http://127.0.0.1:5000

What's next:
- Implement all features: to-dos, routine planner, journaling with autosave, gratitude & kindness calendar with image upload, and the dashboard.
- Build mobile responsive CSS and finalize UI flows.

This README will be expanded with setup and production deployment steps as the project grows.