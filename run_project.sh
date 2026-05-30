#!/bin/bash

echo "======================================"
echo " WiFi Network Usage & Behaviour Monitor"
echo "======================================"

# Ensure we are at project root
cd "$(dirname "$0")"

# Activate virtual environment
source venv/bin/activate

echo "[1/5] Initializing database..."
python3 - <<EOF
from backend.database.models import init_db
init_db()
print("Database initialized.")
EOF

echo "[2/5] Starting packet capture (CTRL+C after 20–30 seconds)..."
sudo python3 -m backend.capture.capture_agent

echo "[3/5] Generating CSV reports..."
python3 backend/reports/export_csv.py

echo "[4/5] Generating PDF report..."
python3 backend/reports/generate_pdf.py

echo "[5/5] Starting Web Dashboard..."
python3 backend/web/app.py
