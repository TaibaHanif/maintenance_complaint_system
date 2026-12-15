import os
from flask import Blueprint, render_template, request, session, flash
from supabase import create_client
from dotenv import load_dotenv
from access import login_required

load_dotenv()
supabase = create_client(os.getenv("SUPABASE_URL", ""), os.getenv("SUPABASE_KEY", ""))

submit_bp = Blueprint("submit", __name__)

CATEGORIES = ["Electrical", "Plumbing", "Furniture", "IT / Network", "Cleanliness", "Other"]
PRIORITIES = ["Low", "Medium", "High"]


@submit_bp.route("/submit", methods=["GET", "POST"])
@login_required
def submit_complaint():
    complaint_id = None

    if request.method == "POST":
        category = request.form.get("category", "").strip()
        building = request.form.get("building", "").strip()
        room = request.form.get("room", "").strip() or "Outdoor / General Area"
        description = request.form.get("description", "").strip()
        priority = request.form.get("priority", "").strip()

        # Room is optional now; all other fields are required
        if not all([category, building, description, priority]):
            flash("Please fill in all required fields.", "danger")
        elif category not in CATEGORIES or priority not in PRIORITIES:
            flash("Invalid category or priority.", "danger")
        else:
            res = supabase.table("complaints").insert({
                "user_id": session["user_id"],
                "category": category,
                "building": building,
                "room": room,
                "description": description,
                "priority": priority,
                "status": "Pending"
            }).execute()
            complaint_id = res.data[0]["id"]

    return render_template("submit.html", categories=CATEGORIES, priorities=PRIORITIES, complaint_id=complaint_id)