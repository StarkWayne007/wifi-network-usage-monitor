import sqlite3
import csv
from datetime import datetime

DB_PATH = "network_monitor.db"


def export_traffic_usage():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        SELECT ip, bytes_sent, bytes_received, packet_count, last_updated
        FROM traffic_usage
    """)

    rows = cur.fetchall()
    conn.close()

    filename = f"reports/csv/traffic_usage_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["IP", "Bytes Sent", "Bytes Received", "Packet Count", "Last Updated"])
        writer.writerows(rows)

    print(f"[+] Traffic usage CSV generated: {filename}")


def export_domain_activity():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        SELECT source_ip, domain, resolved_ip, timestamp
        FROM domain_activity
        ORDER BY timestamp DESC
    """)

    rows = cur.fetchall()
    conn.close()

    filename = f"reports/csv/domain_activity_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Source IP", "Domain", "Resolved IP", "Timestamp"])
        writer.writerows(rows)

    print(f"[+] Domain activity CSV generated: {filename}")


if __name__ == "__main__":
    export_traffic_usage()
    export_domain_activity()
