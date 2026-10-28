"""
Startup Connect Rwanda - Backend
Web application and API gateway for startups, mentors, and investors.
"""

import os
import json
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, jsonify, session
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "startup-connect-rwanda-secret-key-2026")

# Database configuration
MYSQL_USER = os.environ.get("DB_USER", "root")
MYSQL_PASS = os.environ.get("DB_PASSWORD", "")
MYSQL_HOST = os.environ.get("DB_HOST", "localhost")
MYSQL_DB = os.environ.get("DB_NAME", "startup_connect_rw")

MYSQL_URI = f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASS}@{MYSQL_HOST}/{MYSQL_DB}"
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///startup_connect.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# ==============================================================================
# Models
# ==============================================================================

try:
    from flask_sqlalchemy import SQLAlchemy
    db = SQLAlchemy(app)

    class User(db.Model):
        __tablename__ = "users"
        id = db.Column(db.Integer, primary_key=True)
        name = db.Column(db.String(120), nullable=False)
        email = db.Column(db.String(120), unique=True, nullable=False)
        password_hash = db.Column(db.String(255), nullable=False)
        role = db.Column(db.String(30), nullable=False)  # founder, mentor, investor
        region = db.Column(db.String(50), default="Kigali") # regions: Kigali, Northern, Southern, Western, Eastern
        bio = db.Column(db.Text)
        phone = db.Column(db.String(40))
        created_at = db.Column(db.DateTime, default=datetime.utcnow)

        # Cascade deletion on startups
        startups = db.relationship("Startup", backref="founder", lazy=True, cascade="all, delete-orphan")

        def set_password(self, password):
            self.password_hash = generate_password_hash(password)

        def check_password(self, password):
            return check_password_hash(self.password_hash, password)

        def to_dict(self):
            return {
                "id": self.id,
                "name": self.name,
                "email": self.email,
                "role": self.role,
                "region": self.region,
                "bio": self.bio,
                "phone": self.phone,
                "created_at": self.created_at.isoformat() if self.created_at else None
            }

    class Startup(db.Model):
        __tablename__ = "startups"
        id = db.Column(db.Integer, primary_key=True)
        founder_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
        name = db.Column(db.String(150), nullable=False)
        sector = db.Column(db.String(50), nullable=False)  # sectors: AgriTech, FinTech, GreenTech, etc.
        stage = db.Column(db.String(50), nullable=False)   # stages: idea, pre-seed, seed, series a
        region = db.Column(db.String(50), default="Kigali")
        location = db.Column(db.String(100), default="Kigali, Rwanda")
        tagline = db.Column(db.String(255))
        pitch_summary = db.Column(db.Text)
        capital_seeking = db.Column(db.Numeric(12, 2), default=0.0)
        capital_raised = db.Column(db.Numeric(12, 2), default=0.0)
        monthly_revenue = db.Column(db.Numeric(12, 2), default=0.0)
        youth_jobs_created = db.Column(db.Integer, default=0)
        team_size = db.Column(db.Integer, default=1)
        website = db.Column(db.String(255))
        created_at = db.Column(db.DateTime, default=datetime.utcnow)

        # Cascade deletion on investment interests
        investment_interests = db.relationship("InvestmentInterest", backref="startup", lazy=True, cascade="all, delete-orphan")

        def to_dict(self):
            return {
                "id": self.id,
                "founder_id": self.founder_id,
                "name": self.name,
                "sector": self.sector,
                "stage": self.stage,
                "region": self.region,
                "location": self.location,
                "tagline": self.tagline,
                "pitch_summary": self.pitch_summary,
                "capital_seeking": float(self.capital_seeking) if self.capital_seeking else 0.0,
                "capital_raised": float(self.capital_raised) if self.capital_raised else 0.0,
                "monthly_revenue": float(self.monthly_revenue) if self.monthly_revenue else 0.0,
                "youth_jobs_created": self.youth_jobs_created,
                "team_size": self.team_size,
                "website": self.website
            }

    class ConnectionRequest(db.Model):
        __tablename__ = "connection_requests"
        id = db.Column(db.Integer, primary_key=True)
        sender_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
        recipient_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
        request_type = db.Column(db.String(100), nullable=False)
        pitch_summary = db.Column(db.Text)
        status = db.Column(db.String(30), default="Pending")  # status: pending, accepted, declined
        created_at = db.Column(db.DateTime, default=datetime.utcnow)

        def to_dict(self):
            return {
                "id": self.id,
                "sender_id": self.sender_id,
                "recipient_id": self.recipient_id,
                "request_type": self.request_type,
                "pitch_summary": self.pitch_summary,
                "status": self.status,
                "created_at": self.created_at.isoformat() if self.created_at else None
            }

    class MentorshipRequest(db.Model):
        __tablename__ = "mentorship_requests"
        id = db.Column(db.Integer, primary_key=True)
        founder_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
        mentor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
        goals = db.Column(db.Text, nullable=False)
        status = db.Column(db.String(30), default="Pending")  # status: pending, declined, timeslots proposed, scheduled
        decline_reason = db.Column(db.Text)
        proposed_slots_json = db.Column(db.Text) # JSON string of slot choices
        created_at = db.Column(db.DateTime, default=datetime.utcnow)

        sessions = db.relationship("MentorshipSession", backref="mentorship_request", lazy=True, cascade="all, delete-orphan")

        def to_dict(self):
            return {
                "id": self.id,
                "founder_id": self.founder_id,
                "mentor_id": self.mentor_id,
                "goals": self.goals,
                "status": self.status,
                "decline_reason": self.decline_reason,
                "proposed_slots": json.loads(self.proposed_slots_json) if self.proposed_slots_json else [],
                "created_at": self.created_at.isoformat() if self.created_at else None
            }

    class MentorshipSession(db.Model):
        __tablename__ = "mentorship_sessions"
        id = db.Column(db.Integer, primary_key=True)
        request_id = db.Column(db.Integer, db.ForeignKey("mentorship_requests.id", ondelete="CASCADE"))
        founder_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
        mentor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
        scheduled_at = db.Column(db.String(100), nullable=False)
        status = db.Column(db.String(30), default="Scheduled") # status: scheduled, completed
        outcome = db.Column(db.Text)
        rating = db.Column(db.Integer) # 1 to 5 stars
        review = db.Column(db.Text)
        created_at = db.Column(db.DateTime, default=datetime.utcnow)

        def to_dict(self):
            return {
                "id": self.id,
                "request_id": self.request_id,
                "founder_id": self.founder_id,
                "mentor_id": self.mentor_id,
                "scheduled_at": self.scheduled_at,
                "status": self.status,
                "outcome": self.outcome,
                "rating": self.rating,
                "review": self.review,
                "created_at": self.created_at.isoformat() if self.created_at else None
            }

    class InvestmentInterest(db.Model):
        __tablename__ = "investment_interests"
        id = db.Column(db.Integer, primary_key=True)
        investor_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
        startup_id = db.Column(db.Integer, db.ForeignKey("startups.id", ondelete="CASCADE"), nullable=False)
        amount = db.Column(db.Numeric(12, 2), nullable=False)
        note = db.Column(db.Text)
        status = db.Column(db.String(40), default="Expressed") # status: expressed, in due diligence, term sheet offered, passed
        created_at = db.Column(db.DateTime, default=datetime.utcnow)

        def to_dict(self):
            return {
                "id": self.id,
                "investor_id": self.investor_id,
                "startup_id": self.startup_id,
                "amount": float(self.amount) if self.amount else 0.0,
                "note": self.note,
                "status": self.status,
                "created_at": self.created_at.isoformat() if self.created_at else None
            }

    class DirectMessage(db.Model):
        __tablename__ = "direct_messages"
        id = db.Column(db.Integer, primary_key=True)
        sender_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
        recipient_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
        text = db.Column(db.Text, nullable=False)
        created_at = db.Column(db.DateTime, default=datetime.utcnow)

        def to_dict(self):
            return {
                "id": self.id,
                "sender_id": self.sender_id,
                "recipient_id": self.recipient_id,
                "text": self.text,
                "created_at": self.created_at.isoformat() if self.created_at else None
            }

except ImportError:
    db = None

# ==============================================================================
# Page routes
# ==============================================================================

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        role = request.form.get("role", "founder")
        return redirect(url_for(f"dashboard_{role}"))
    return render_template("signup.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        role = request.form.get("role", "founder")
        return redirect(url_for(f"dashboard_{role}"))
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

@app.route("/dashboard")
def dashboard():
    role = session.get("user_role", "founder")
    return redirect(url_for(f"dashboard_{role}"))

@app.route("/dashboard-founder")
def dashboard_founder():
    return render_template("dashboard_founder.html")

@app.route("/dashboard-mentor")
def dashboard_mentor():
    return render_template("dashboard_mentor.html")

@app.route("/dashboard-investor")
def dashboard_investor():
    return render_template("dashboard_investor.html")

@app.route("/directory")
def directory():
    return render_template("directory.html")

@app.route("/connections")
def connections():
    return render_template("connections.html")

@app.route("/profile_data.json")
def get_profile_data_file():
    candidates = ["profile_data.json", "static/profile_data.json", "user_profile.json"]
    for path in candidates:
        if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    return jsonify(json.load(f))
            except Exception as e:
                return jsonify({"error": str(e)}), 500
    return jsonify({"error": "Profile data file not present in project", "loaded": False}), 404

# ==============================================================================
# API endpoints
# ==============================================================================

@app.route("/api/health")
def api_health():
    return jsonify({
        "status": "healthy",
        "service": "Startup Connect Rwanda API Gateway",
        "database": "connected" if db else "in-memory-client-fallback",
        "timestamp": datetime.utcnow().isoformat()
    })


if __name__ == '__main__':
    app.run(port=5000, debug=True)
