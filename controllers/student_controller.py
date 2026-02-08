from flask import Blueprint, render_template, request
import json

from models.credit_evaluator import CreditEvaluator
from models.project_evaluator import ProjectEvaluator
from models.graduation_result import GraduationResult

student_bp = Blueprint("student", __name__)

@student_bp.route("/")
def list_students():
    with open("data/students.json", encoding="utf-8") as f:
        students = json.load(f)
    return render_template("students.html", students=students)

@student_bp.route("/evaluate/<student_id>")
def evaluate(student_id):
    with open("data/students.json", encoding="utf-8") as f:
        students = json.load(f)
    with open("data/credits.json", encoding="utf-8") as f:
        credits = json.load(f)
    with open("data/projects.json", encoding="utf-8") as f:
        projects = json.load(f)

    student = next(s for s in students if s["student_id"] == student_id)
    credit = next(c for c in credits if c["student_id"] == student_id)
    project = next(
    (p for p in projects if p.get("student_id") == student_id),
    {"status": "ไม่มีข้อมูลโครงงาน"}
)

    credit_pass = CreditEvaluator.evaluate(credit["total_credits"])
    project_pass = ProjectEvaluator.evaluate(project["project_status"])
    can_graduate = credit_pass and project_pass

    return render_template(
        "evaluate.html",
        student=student,
        credit=credit,
        project=project,
        can_graduate=can_graduate
    )

@student_bp.route("/save", methods=["POST"])
def save_result():
    student_id = request.form["student_id"]
    can_graduate = request.form["can_graduate"] == "true"

    result = "จบการศึกษาได้" if can_graduate else "ยังไม่จบ"
    GraduationResult.save(student_id, result)

    return render_template("result.html", result=result)
