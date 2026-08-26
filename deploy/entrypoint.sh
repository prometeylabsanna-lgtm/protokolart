#!/usr/bin/env bash
set -euo pipefail

echo "==> Waiting for PostgreSQL..."
python3 <<'PY'
import os
import sys
import time

import psycopg2

url = os.environ.get("DATABASE_URL", "")
if not url:
    sys.exit(0)
for _ in range(30):
    try:
        psycopg2.connect(url)
        print("==> DB ready")
        break
    except psycopg2.OperationalError:
        time.sleep(2)
else:
    print("FATAL: DB not ready")
    sys.exit(1)
PY

echo "==> Django check + migrate + collectstatic + seed"
python3 manage.py check --deploy
python3 manage.py migrate --noinput
python3 manage.py collectstatic --noinput
python3 manage.py seed_protokolart

exec "$@"
