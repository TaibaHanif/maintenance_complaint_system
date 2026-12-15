import os
from dotenv import load_dotenv
load_dotenv()
from flask import Flask, redirect, url_for, session
from access import login_required
from staff import staff_bp
from feedback import feedback_bp
from views import views_bp

app = Flask(__name__)
app.register_blueprint(feedback_bp)
app.register_blueprint(staff_bp)
app.register_blueprint(views_bp)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

@app.route("/")
def index():
    if "user_id" in session:
        return redirect(url_for("home"))

    return redirect(url_for("login"))

@app.route("/home")
@login_required
def home():

    role = session.get("role")

    if role == "user":
        return redirect("/my-complaints")

    elif role == "staff":
        return redirect("/staff/complaints")

    elif role == "admin":
        return redirect("/admin/complaints")

    return "Not allowed", 403

if __name__ == "__main__":
    app.run(debug=True)
