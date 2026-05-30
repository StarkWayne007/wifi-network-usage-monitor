from scapy.all import DNS, DNSQR, DNSRR
from datetime import datetime
from backend.database.models import get_connection


def log_domain(source_ip, domain, resolved_ip=None):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO domain_activity (source_ip, domain, resolved_ip, timestamp)
        VALUES (?, ?, ?, ?)
    """, (source_ip, domain, resolved_ip, datetime.now()))

    conn.commit()
    conn.close()


def parse_dns(packet):
    if packet.haslayer(DNS) and packet.haslayer(DNSQR):
        dns = packet[DNS]
        src_ip = packet[0][1].src

        domain = dns[DNSQR].qname.decode(errors="ignore").rstrip(".")
        resolved_ip = None

        if dns.an and isinstance(dns.an, DNSRR):
            resolved_ip = dns.an.rdata

        log_domain(src_ip, domain, str(resolved_ip))
