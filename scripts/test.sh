#!/bin/sh
set -e

# Run the pytest suite in Docker. Dependencies live in .venv-test/ and are reinstalled only when a requirements file changes.
docker run --rm -v "$(pwd):/app" -w /app -e PROVIDER=demo python:3.11-slim-bookworm sh -c '
  mkdir -p /config /logs /certs
  REQ_HASH=$(cat requirements.txt requirements-dev.txt | sha256sum | cut -d" " -f1)
  if [ ! -f .venv-test/.req-hash ] || [ "$(cat .venv-test/.req-hash)" != "$REQ_HASH" ]; then
    rm -rf .venv-test
    python -m venv .venv-test
    .venv-test/bin/pip install --quiet --no-cache-dir -r requirements.txt -r requirements-dev.txt
    printf "%s" "$REQ_HASH" > .venv-test/.req-hash
  fi
  .venv-test/bin/python -m pytest -q
'
