import os
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()
supabase = create_client(os.getenv("SUPABASE_URL", ""), os.getenv("SUPABASE_KEY", ""))

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")

        # Check all rules
        if not all([name, email, password, confirm]):
            flash("All fields are required.", "danger")
        elif "@" not in email or "." not in email:
            flash("Please enter a valid email address.", "danger")
        elif len(password) < 6:
            flash("Password must be at least 6 characters.", "danger")
        elif password != confirm:
            flash("Passwords do not match.", "danger")
        elif supabase.table("users").select("id").eq("email", email).execute().data:
            flash("This email is already registered.", "danger")
        else:
            # Save new user
            supabase.table("users").insert({
                "name": name,
                "email": email,
                "password_hash": generate_password_hash(password),
                "role": "user"
            }).execute()
            flash("Registration successful! Please log in.", "success")

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        users = supabase.table("users").select("*").eq("email", email).execute().data

        if users and check_password_hash(users[0]["password_hash"], password):
            session["user_id"] = users[0]["id"]
            session["role"] = users[0]["role"]
            return redirect("/home")

        flash("Invalid email or password", "danger")

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))