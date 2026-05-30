import sqlite3

DB_PATH = "network_monitor.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_traffic_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS traffic_usage (
        ip TEXT PRIMARY KEY,
        bytes_sent INTEGER DEFAULT 0,
        bytes_received INTEGER DEFAULT 0,
        packet_count INTEGER DEFAULT 0,
        last_updated TEXT
    )
    """)

    conn.commit()
    conn.close()


def init_domain_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS domain_activity (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        source_ip TEXT,
        domain TEXT,
        resolved_ip TEXT,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()


def init_db():
    init_traffic_table()
    init_domain_table()


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully.")

