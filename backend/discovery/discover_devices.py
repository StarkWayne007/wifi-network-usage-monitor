#!/usr/bin/env python3

import subprocess
import csv
import time
from datetime import datetime

OUI_DB = "/usr/share/wireshark/manuf"  # Preinstalled in Kali
OUTPUT_CSV = "devices_discovered.csv"


def load_oui_database():
    vendors = {}
    try:
        with open(OUI_DB, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                if line.startswith("#") or not line.strip():
                    continue
                parts = line.split()
                if len(parts) >= 2:
                    prefix = parts[0].replace(":", "").upper()
                    vendor = " ".join(parts[1:])
                    vendors[prefix] = vendor
    except FileNotFoundError:
        print("[!] OUI database not found")
    return vendors


def get_vendor(mac, vendors):
    mac_prefix = mac.replace(":", "").upper()[:6]
    return vendors.get(mac_prefix, "Unknown")


def arp_scan():
    devices = {}
    result = subprocess.run(
        ["arp", "-an"],
        capture_output=True,
        text=True
    )

    for line in result.stdout.splitlines():
        if "(" in line and ")" in line:
            try:
                ip = line.split("(")[1].split(")")[0]
                mac = line.split(" at ")[1].split(" ")[0]
                if mac != "<incomplete>":
                    devices[ip] = mac
            except IndexError:
                continue
    return devices


def active_arp_probe():
    subprocess.run(
        ["arping", "-c", "2", "-f", "255.255.255.255"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )


def main():
    print("[*] Starting device discovery")
    vendors = load_oui_database()
    discovered = {}

    active_arp_probe()
    time.sleep(2)

    arp_devices = arp_scan()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for ip, mac in arp_devices.items():
        vendor = get_vendor(mac, vendors)
        if ip not in discovered:
            discovered[ip] = {
                "ip": ip,
                "mac": mac,
                "vendor": vendor,
                "first_seen": now,
                "last_seen": now
            }
        else:
            discovered[ip]["last_seen"] = now

    print("\nDiscovered Devices:")
    print("-" * 60)
    for d in discovered.values():
        print(f"{d['ip']:15} {d['mac']:18} {d['vendor']}")

    with open(OUTPUT_CSV, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["ip", "mac", "vendor", "first_seen", "last_seen"]
        )
        writer.writeheader()
        for d in discovered.values():
            writer.writerow(d)

    print(f"\n[+] Device list saved to {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
