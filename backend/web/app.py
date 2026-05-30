from flask import Flask, render_template, send_from_directory
import sqlite3
import os

DB_PATH = "network_monitor.db"
CSV_DIR = "reports/csv"
PDF_DIR = "reports/pdf"

app = Flask(__name__)


def get_db():
    return sqlite3.connect(DB_PATH)


@app.route("/")
def dashboard():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT ip, bytes_sent, bytes_received, packet_count
        FROM traffic_usage
    """)
    traffic = cur.fetchall()

    cur.execute("""
        SELECT domain, COUNT(*) as hits
        FROM domain_activity
        GROUP BY domain
        ORDER BY hits DESC
        LIMIT 10
    """)
    domains = cur.fetchall()

    conn.close()
    return render_template("dashboard.html",
                           traffic=traffic,
                           domains=domains)


@app.route("/download/csv/<filename>")
def download_csv(filename):
    return send_from_directory(CSV_DIR, filename, as_attachment=True)


@app.route("/download/pdf/<filename>")
def download_pdf(filename):
    return send_from_directory(PDF_DIR, filename, as_attachment=True)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
