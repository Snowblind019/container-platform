#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

mkdir -p secrets
if [ ! -s secrets/db_password.txt ]; then
  openssl rand -hex 16 > secrets/db_password.txt
  chmod 644 secrets/db_password.txt
fi

GIT_SHA=$(git rev-parse --short HEAD)
export GIT_SHA
docker compose up -d --build

for _ in $(seq 1 20); do
  if curl -fs localhost:8000/readyz; then
    echo
    echo "UP"
    exit 0
  fi
  sleep 1
done

echo "NOT READY"
exit 1
