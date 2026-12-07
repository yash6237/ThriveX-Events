# ThriveX — Event & Exhibition Booking Platform

A Flask + SQLite web app for running an exhibition or trade show end to end: exhibitor booth
bookings (basic / premium / VIP), visitor tickets, QR codes, invoices and receipts, sponsor and
admin dashboards, and a live event bulletin.

## Stack

- **Backend:** Python, Flask 2.3, Werkzeug password hashing, SQLite
- **Frontend:** Jinja2 templates + hand-written CSS/JS
- **Extras:** `qrcode` + Pillow for ticket/booth QR codes

## Run locally

```bash
pip install -r requirements.txt
python init_db.py     # creates the SQLite schema and demo rows
python main.py        # http://127.0.0.1:5000
```

## What is inside

- `templates/` — visitor, exhibitor, booth, tickets, payments, invoice/receipt, sponsor, VIP,
  admin and bulletin pages.
- `main.py` — all routes: registration/login, booth booking, payments, QR generation, admin views.
- `create_*.py` — small one-off migration scripts used while building the schema.

## Deliberately not committed

- `*.db` databases (contain user rows)
- `static/uploads/`, `static/combined/`, `static/qrcodes/` (user uploads, invoices, generated QR
  images)
- Large demo media

## Known issues / next steps

- `app.secret_key` is hardcoded — move it to an environment variable before deploying.
- The many `create_*.py` scripts should become proper migrations.
- Payments are recorded manually; no gateway is integrated.
