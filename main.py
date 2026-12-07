from flask import Flask, render_template, request, redirect, url_for, abort, session
import sqlite3
import os
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
import qrcode
import uuid
import os

app = Flask(__name__)

# SECRET KEY
app.secret_key = "thrivex_secret_key"

# =========================
# UPLOAD CONFIG
# =========================
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# =========================
# DATABASE
# =========================


def get_db():
    db_path = os.path.abspath("expo.db")
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


# =========================
# HOME
# =========================
@app.route("/")
def home():
    return render_template("index.html")


# =========================
# CURRENT EVENTS
# =========================
@app.route("/current_events")
def current_events():
    conn = get_db()
    events = conn.execute("SELECT * FROM events").fetchall()
    conn.close()
    return render_template("current_events.html", events=events)


# =========================
# EVENT DETAILS
# =========================
@app.route("/event/<int:event_id>")
def event_details(event_id):

    conn = get_db()

    event = conn.execute(
        "SELECT * FROM events WHERE id=?",
        (event_id,)
    ).fetchone()

    conn.close()

    if event is None:
        abort(404)

    return render_template("event_detail.html", event=event)


# =========================
# LOGIN
# =========================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        conn = get_db()

        user = conn.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        ).fetchone()

        if user is None:
            conn.close()
            return "User not found"

        if user["password"] is None:
            conn.close()
            return "Account corrupted. Please register again."

        if check_password_hash(user["password"], password):

            session["user"] = user["email"]

            # save seat if selected before login
            if "selected_seat" in session:

                seat = session["selected_seat"]

                conn.execute(
                    "UPDATE users SET seat=? WHERE email=?",
                    (seat, email)
                )

                conn.commit()

                session.pop("selected_seat")

            conn.close()

            return redirect(url_for("exhibitorboard"))

        else:
            conn.close()
            return "Invalid email or password"

    return render_template("login.html")


# =========================
# LOGOUT
# =========================
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("home"))


# =========================
# REGISTRATION
# =========================
@app.route("/Registration", methods=["GET", "POST"])
def Registration():

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        company = request.form.get("company")
        category = request.form.get("category")
        details = request.form.get("details")
        password = request.form.get("password")

        hashed_password = generate_password_hash(password)

        conn = get_db()

        conn.execute("""
        INSERT INTO users (name,email,phone,company,category,details,password)
        VALUES (?,?,?,?,?,?,?)
        """, (name, email, phone, company, category, details, hashed_password))

        conn.commit()
        conn.close()

        # ✅ ADDED LOGIC (only this part new)

        if category == "Visitor":
            return redirect("/visitor")

        if category == "Exhibitor":
            return redirect("/exhibitor")

    return render_template("Registration.html")


# =========================
# RESET SEATS
# =========================
@app.route("/reset")
def reset():

    conn = get_db()

    # Reset all seat types
    conn.execute("UPDATE vip_seats SET status='available'")
    conn.execute("UPDATE premium_seats SET status='available'")
    conn.execute("UPDATE basic_seats SET status='available'")
    conn.execute("UPDATE users SET seat=NULL")

    conn.commit()
    conn.close()

    return "All seats reset successfully"


# =========================
# EXHIBITOR PAGE
# =========================
@app.route("/exhibitor")
def exhibitor():
    return render_template("exhibitor.html")


# =========================
# BOOTH PAGE
# =========================
@app.route("/booth")
def booth():

    if "user" not in session:
        return redirect(url_for("login"))

    seat = request.args.get("seat")

    return render_template("booth.html", seat=seat)


# =========================
# BULLETIN
# =========================
@app.route("/bulletin")
def bulletin():

    if "user" not in session:
        return redirect(url_for("login"))

    return render_template("bulletin.html")


# =========================
# CUSTOMIZATION
# =========================
@app.route("/customization", methods=["GET", "POST"])
def customization():

    if "user" not in session:
        return redirect(url_for("login"))

    email = session["user"]

    conn = get_db()

    data = conn.execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
    ).fetchone()

    if request.method == "POST":

        logo = request.files.get("logo")

        filename = data["logo"]

        if logo and logo.filename != "":
            filename = secure_filename(logo.filename)

            logo.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

        conn.execute(
            "UPDATE users SET logo=? WHERE email=?",
            (filename, email)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("exhibitorboard"))

    conn.close()

    return render_template("customization.html", data=data)


@app.route("/remove_logo", methods=["POST"])
def remove_logo():

    if "user" not in session:
        return redirect(url_for("login"))

    email = session["user"]

    conn = get_db()

    conn.execute(
        "UPDATE users SET logo=NULL WHERE email=?",
        (email,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("customization"))

# =========================
# SETTINGS
# =========================


@app.route("/settings")
def settings():

    if "user" not in session:
        return redirect(url_for("login"))

    return render_template("settings.html")


# =========================
# OTHER PAGES
# =========================
@app.route("/sponsor")
def sponsor():
    return render_template("sponsor.html")


@app.route("/media")
def media():
    return render_template("media.html")


@app.route("/stall")
def stall():
    return render_template("stall.html")


# =========================
# STALL TYPES
# =========================
@app.route("/premium")
def premium():

    conn = get_db()

    seats = conn.execute(
        "SELECT * FROM premium_seats ORDER BY CAST(SUBSTR(seat_number,2) AS INTEGER)"
    ).fetchall()

    conn.close()

    return render_template("premium.html", seats=seats)


@app.route("/basic")
def basic():

    conn = get_db()

    seats = conn.execute(
        "SELECT * FROM basic_seats ORDER BY CAST(SUBSTR(seat_number,2) AS INTEGER)"
    ).fetchall()

    conn.close()

    return render_template("basic.html", seats=seats)


@app.route("/VIP")
def VIP():

    conn = get_db()
    seats = conn.execute(
        "SELECT * FROM vip_seats ORDER BY CAST(SUBSTR(seat_number, 2) AS INTEGER)"
    ).fetchall()
    conn.close()

    return render_template("VIP.html", seats=seats)


@app.route("/book_premium", methods=["POST"])
def book_premium():

    seat = request.form.get("seat_number")

    if not seat:
        return redirect(url_for("premium"))

    conn = get_db()

    conn.execute("""
        UPDATE premium_seats
        SET status='booked'
        WHERE seat_number=? AND status='available'
    """, (seat,))

    conn.commit()
    conn.close()

    return redirect(url_for("bookingsummary", seat=seat))


@app.route("/book_basic", methods=["POST"])
def book_basic():

    seat = request.form.get("seat_number")

    if not seat:
        return redirect(url_for("basic"))

    conn = get_db()

    conn.execute("""
    UPDATE basic_seats
    SET status='booked'
    WHERE seat_number=? AND status='available'
    """, (seat,))

    conn.commit()
    conn.close()

    return redirect(url_for("bookingsummary", seat=seat))

# =========================
# VIP BOOKING
# =========================


@app.route("/book_vip", methods=["POST"])
def book_vip():

    seat = request.form.get("seat_number")

    if not seat:
        return redirect(url_for("VIP"))

    conn = get_db()

    conn.execute("""
    UPDATE vip_seats
    SET status='booked'
    WHERE seat_number=? AND status='available'
    """, (seat,))

    conn.commit()
    conn.close()

    return redirect(url_for("bookingsummary", seat=seat))


# =========================
# BOOKING SUMMARY
# =========================
@app.route("/bookingsummary")
def bookingsummary():

    seat = request.args.get("seat")

    return render_template("bookingsummary.html", seat=seat)


# =========================
# PAYMENT
# =========================
@app.route("/payment")
def payment():

    seat = request.args.get("seat")

    return render_template("payment.html", seat=seat)


# =========================
# CONFIRM PAYMENT
# =========================
@app.route("/confirm_payment", methods=["POST"])
def confirm_payment():

    seat = request.form.get("seat")

    session["selected_seat"] = seat

    return redirect(url_for("login"))


# =========================
# PAYMENT SUCCESS
# =========================
@app.route("/success")
def success():

    seat = request.args.get("seat")

    return render_template("success.html", seat=seat)


# =========================
# DASHBOARD
# =========================
@app.route("/exhibitorboard")
def exhibitorboard():

    if "user" not in session:
        return redirect(url_for("login"))

    email = session["user"]

    conn = get_db()

    user = conn.execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
    ).fetchone()

    conn.close()

    logo = "uploads/default.png"

    if user["logo"]:
        logo = f"uploads/{user['logo']}"

    return render_template(
        "exhibitorboard.html",
        seat=user["seat"],
        logo=logo
    )


@app.route("/admin", methods=["GET", "POST"])
def admin():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "admin123":
            session["admin"] = True
            return redirect(url_for("admin_dashboard"))

        return "Invalid admin credentials"

    return render_template("admin_login.html")


@app.route("/admin_dashboard")
def admin_dashboard():

    if not session.get("admin"):
        return redirect(url_for("admin"))

    conn = get_db()

    users = conn.execute("SELECT * FROM users").fetchall()

    conn.close()

    return render_template("admin.html", users=users)


@app.route("/delete_user/<int:user_id>")
def delete_user(user_id):

    if not session.get("admin"):
        return redirect(url_for("admin"))

    conn = get_db()

    conn.execute(
        "DELETE FROM users WHERE id=?",
        (user_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("admin_dashboard"))


@app.route("/visitor")
def visitor():
    return render_template("visitor.html")


@app.route("/tickets")
def tickets():
    return render_template("tickets.html")


@app.route("/buyticket")
def buyticket():

    ticket_type = request.args.get("type")
    people = request.args.get("people")

    # create unique ticket id
    ticket_id = str(uuid.uuid4())[:8]

    # QR data
    qr_data = f"TicketID:{ticket_id},Type:{ticket_type},People:{people}"

    # create qr
    img = qrcode.make(qr_data)

    # ensure folder exists
    os.makedirs("static/qrcodes", exist_ok=True)

    path = f"static/qrcodes/{ticket_id}.png"

    img.save(path)

    return render_template(
        "digital_ticket.html",
        ticket_type=ticket_type,
        people=people,
        ticket_id=ticket_id
    )


@app.route("/invoice/<ticket_id>")
def invoice(ticket_id):

    conn = get_db()

    user = conn.execute(
        "SELECT * FROM users WHERE seat=?",
        (ticket_id,)
    ).fetchone()

    name = user["name"]
    email = user["email"]
    seat = user["seat"]

    price = 5000   # fixed price if not stored in DB

    qr_data = f"""
Event: InnovateX Exhibition
Seat: {seat}
Entry: VIP Booth

Status: Confirmed
"""

    qr_folder = "static/uploads/qr"
    os.makedirs(qr_folder, exist_ok=True)

    qr_path = f"{qr_folder}/{seat}.png"

    if not os.path.exists(qr_path):
        qr = qrcode.make(qr_data)
        qr.save(qr_path)

    return render_template(
        "invoice.html",
        ticket_id=seat,
        name=name,
        email=email,
        seat=seat,

        qr_code=f"/static/uploads/qr/{seat}.png"
    )


# =========================
# RUN SERVER
# =========================
if __name__ == "__main__":
    app.run(debug=True)
