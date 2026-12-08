from flask import Flask, render_template, request, redirect, url_for, flash
from models import GradeBook

app = Flask(__name__)
app.secret_key = "change-this-for-local-development"

gradebook = GradeBook()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("student_name", "").strip()
        score1 = request.form.get("score1", "").strip()
        score2 = request.form.get("score2", "").strip()

        try:
            student = gradebook.add_student(name, score1, score2)
            flash(f"{student.name} was added successfully.", "success")
        except ValueError as error:
            flash(str(error), "error")

        return redirect(url_for("index"))

    return render_template("index.html", students=gradebook.students,
                           passing_threshold=gradebook.PASSING_THRESHOLD)

@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    if gradebook.delete_student(student_id):
        flash("Student record deleted.", "success")
    else:
        flash("Student record was not found.", "error")
    return redirect(url_for("index"))

@app.route("/reset", methods=["POST"])
def reset_records():
    gradebook.clear()
    flash("All student records have been cleared.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
