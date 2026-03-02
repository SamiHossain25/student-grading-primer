from flask import Flask, jsonify, request
from flask_cors import CORS

import db

app = Flask(__name__)
CORS(app)

# Instructions:
# - Use the functions in backend/db.py in your implementation.
# - You are free to use additional data structures in your solution
# - You must define and tell your tutor one edge case you have devised and how you have addressed this

def error(message="Not found"):
    # Spec: all errors return 404
    return jsonify({"error": message}), 404

@app.route("/students")
def get_students():
    """
    Route to fetch all students from the database
    return: Array of student objects
    """
    try:
        students = db.get_all_students()
        return jsonify(students), 200
    except Exception:
        # DB errors also treated as 404 per spec simplicity
        return error("Could not fetch students")


@app.route("/students", methods=["POST"])
def create_student():
    """
    Route to create a new student
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The created student if successful
    """

    data = request.get_json(silent=True)
    if data is None or not isinstance(data, dict):
        return error("Request body must be JSON")

    name = data.get("name")
    course = data.get("course")
    mark = data.get("mark", None)

    if name is None or course is None:
        return error("Missing name or course")

    if not isinstance(name, str) or not isinstance(course, str):
        return error("Invalid name or course")

    name = name.strip()
    course = course.strip()

    if name == "" or course == "":
        return error("Invalid name or course")

    if mark is None:
        mark_int = 0
    else:
        try:
            mark_int = int(mark)
        except Exception:
            return error("Invalid mark")

    try:
        created = db.insert_student(name, course, mark_int)
        return jsonify(created), 200
    except Exception:
        return error("Could not create student")

@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """
    Route to update student details by id
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The updated student if successful
    """
    data = request.get_json(silent=True)
    if data is None or not isinstance(data, dict):
        return error("Request body must be JSON")

    try:
        existing = db.get_student_by_id(student_id)
    except Exception:
        return error("Could not fetch student")

    if existing is None:
        return error("Student not found")

    name = data.get("name", None)
    course = data.get("course", None)
    mark = data.get("mark", None)

    if "name" in data:
        if name is None or not isinstance(name, str) or name.strip() == "":
            return error("Invalid name")
        name = name.strip()
    else:
        name = None

    if "course" in data:
        if course is None or not isinstance(course, str) or course.strip() == "":
            return error("Invalid course")
        course = course.strip()
    else:
        course = None

    if "mark" in data:
        if mark is None:
            return error("Invalid mark")
        try:
            mark_int = int(mark)
        except Exception:
            return error("Invalid mark")
    else:
        mark_int = None

    try:
        updated = db.update_student(student_id, name=name, course=course, mark=mark_int)
        if updated is None:
            return error("Student not found")
        return jsonify(updated), 200
    except Exception:
        return error("Could not update student")


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """
    Route to delete student by id
    return: The deleted student
    """
    try:
        deleted = db.delete_student(student_id)
        if deleted is None:
            return error("Student not found")
        return jsonify(deleted), 200
    except Exception:
        return error("Could not delete student")


@app.route("/stats")
def get_stats():
    """
    Route to show the stats of all student marks
    return: An object with the stats (count, average, min, max)
    """
    try:
        students = db.get_all_students()
    except Exception:
        return error("Could not fetch students")

    if students is None or len(students) == 0:
        return error("No students")

    marks = []
    for s in students:
        m = s.get("mark", None)
        if isinstance(m, int):
            marks.append(m)

    if len(marks) == 0:
        return error("No marks")

    count = len(marks)
    total = 0
    for m in marks:
        total += m

    stats = {
        "count": count,
        "average": total / count,
        "min": min(marks),
        "max": max(marks),
    }
    return jsonify(stats), 200


@app.route("/")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
