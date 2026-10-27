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

    
if __name__ == '__main__':
    app.run(port=5000, debug=True)
