from flask import Blueprint, render_template, Response, request, session, redirect
from .detector import generate_frames
from database.logger import get_logs

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/video_feed')
def video_feed():
    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )

@main.route("/logs")
def logs():
    logs = get_logs()
    return render_template("logs.html", logs=logs)

@main.route('/export')
def export():
    logs = get_logs()

    def generate():
        yield "Status,Confidence,Timestamp\n"
        for log in logs:
            yield f"{log[0]},{log[1]},{log[2]}\n"

    return Response(
        generate(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=logs.csv"}
    )

# ✅ FIXED
@main.route("/stats")
def stats():
    logs = get_logs()
    total = len(logs)
    mask = len([l for l in logs if l[0] == "Mask"])
    no_mask = total - mask
    return {"total": total, "mask": mask, "no_mask": no_mask}

# ✅ FIXED
@main.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form["username"] == "admin" and request.form["password"] == "1234":
            session["user"] = True
            return redirect("/")
    return render_template("login.html")
