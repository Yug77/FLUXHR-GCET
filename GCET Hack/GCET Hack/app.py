from flask import Flask, redirect, request, session
import sqlite3

app = Flask(__name__, static_folder=".", static_url_path="")
app.secret_key = "fluxhr_secret"

DB_NAME = "fluxhr.db"

# -------------------- DB --------------------
def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

# -------------------- ROOT --------------------
@app.route("/")
def home():
    return app.send_static_file("index.html")

# -------------------- LOGIN --------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        ).fetchone()

        if user:
            session["role"] = user["role"]

            if user["role"] == "admin":
                return redirect("/admin-dashboard")
            else:
                return redirect("/employee-dashboard")

        return "Invalid login"

    return app.send_static_file("login.html")

# -------------------- DASHBOARDS --------------------
@app.route("/admin-dashboard")
def admin_dashboard():
    if session.get("role") != "admin":
        return redirect("/login")
    return app.send_static_file("admin_dashboard.html")

@app.route("/employee-dashboard")
def employee_dashboard():
    if session.get("role") != "employee":
        return redirect("/login")
    return app.send_static_file("employee-dashboard.html")

# -------------------- PAGES --------------------
@app.route("/attendance")
def attendance():
    if "role" not in session:
        return redirect("/login")
    return app.send_static_file("attendance.html")

@app.route("/leave")
def leave():
    if "role" not in session:
        return redirect("/login")
    return app.send_static_file("leave_emp.html")

@app.route("/payroll")
def payroll():
    if "role" not in session:
        return redirect("/login")
    return app.send_static_file("payroll.html")

# -------------------- LOGOUT --------------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

# -------------------- RUN --------------------
if __name__ == "__main__":
    app.run(debug=True)
