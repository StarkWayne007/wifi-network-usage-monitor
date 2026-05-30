# WiFi Network Usage & Behaviour Monitoring System

## Overview

A Python-based network monitoring and traffic analysis system that captures packets, analyzes traffic usage, detects accessed domains, generates reports, and provides a user-friendly dashboard.

## Features

* Device discovery using ARP scanning
* Live packet capture using Scapy
* Traffic usage monitoring
* DNS-based domain analysis
* SQLite database storage
* CSV report generation
* PDF report generation
* Flask-based dashboard
* Android/browser accessible interface

## Technology Stack

* Python 3
* Scapy
* Flask
* SQLite
* ReportLab
* VirtualBox / Kali Linux
* ngrok (optional)

## Project Structure

```text
backend/
 ├── capture/
 ├── database/
 ├── discovery/
 ├── parsers/
 ├── reports/
 └── web/

reports/
docs/
run_project.sh
```

## Installation

```bash
git clone <repo_url>
cd wifi-monitor

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

## Run Project

```bash
./run_project.sh
```

## Dashboard

Open:

```text
http://127.0.0.1:5000
```

## Limitations

* NAT-based VMs limit host traffic visibility
* DNS-over-HTTPS reduces domain visibility
* Multi-device discovery depends on deployment environment

## Future Scope

* Router integration
* ML-based anomaly detection
* Docker deployment
* Real-time alerts

## Authors

Project Team Members:
* Ankit Kumar Ranjan
* Jinesh Mithul Mehta
* Kavya Kenia (Cyber Security)
* Rishikesh Sahu
