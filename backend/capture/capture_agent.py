#!/usr/bin/env python3

from scapy.all import sniff, IP
from datetime import datetime
from backend.database.models import init_db, get_connection
from backend.parsers.dns_parser import parse_dns


def update_usage(ip, sent=0, received=0):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT ip FROM traffic_usage WHERE ip=?", (ip,))
    exists = cur.fetchone()

    if not exists:
        cur.execute("""
            INSERT INTO traffic_usage
            (ip, bytes_sent, bytes_received, packet_count, last_updated)
            VALUES (?, ?, ?, ?, ?)
        """, (ip, sent, received, 1, datetime.now()))
    else:
        cur.execute("""
            UPDATE traffic_usage
            SET bytes_sent = bytes_sent + ?,
                bytes_received = bytes_received + ?,
                packet_count = packet_count + 1,
                last_updated = ?
            WHERE ip = ?
        """, (sent, received, datetime.now(), ip))

    conn.commit()
    conn.close()


def process_packet(packet):
    if packet.haslayer(IP):
        ip_layer = packet[IP]
        size = len(packet)

        update_usage(ip_layer.src, sent=size)
        update_usage(ip_layer.dst, received=size)

    parse_dns(packet)


def main():
    print("[*] Initializing database")
    init_db()

    print("[*] Starting packet capture (CTRL+C to stop)")
    sniff(prn=process_packet, store=False)


def start_capture():
    main()


if __name__ == "__main__":
    main()

