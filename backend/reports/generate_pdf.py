import sqlite3
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

DB_PATH = "network_monitor.db"


def generate_pdf_report():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        SELECT ip, bytes_sent, bytes_received, packet_count
        FROM traffic_usage
    """)
    traffic_rows = cur.fetchall()

    cur.execute("""
        SELECT domain, COUNT(*) as hits
        FROM domain_activity
        GROUP BY domain
        ORDER BY hits DESC
        LIMIT 10
    """)
    top_domains = cur.fetchall()

    conn.close()

    filename = f"reports/pdf/network_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    c = canvas.Canvas(filename, pagesize=A4)

    width, height = A4
    y = height - 50

    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, "WiFi Network Usage & Behaviour Report")
    y -= 30

    c.setFont("Helvetica", 10)
    c.drawString(50, y, f"Generated on: {datetime.now()}")
    y -= 40

    # Traffic summary
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Traffic Usage Summary")
    y -= 20

    c.setFont("Helvetica", 9)
    for row in traffic_rows:
        line = f"IP: {row[0]} | Sent: {row[1]} bytes | Received: {row[2]} bytes | Packets: {row[3]}"
        c.drawString(50, y, line)
        y -= 15
        if y < 50:
            c.showPage()
            y = height - 50

    # New page for domains
    c.showPage()
    y = height - 50

    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Top Accessed Domains")
    y -= 20

    c.setFont("Helvetica", 10)
    for domain, hits in top_domains:
        c.drawString(50, y, f"{domain} — {hits} DNS queries")
        y -= 15

    c.save()
    print(f"[+] PDF report generated: {filename}")


if __name__ == "__main__":
    generate_pdf_report()
