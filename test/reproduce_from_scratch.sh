#!/bin/sh
# Reproduce the full pipeline from a clean clone in a temp directory.
# If this passes, the research object is self-contained and doesn't
# depend on accumulated state on any machine.
set -eux
PS4='> '

repo_url="${1:?Usage: $0 <repo-url-or-path>}"

cd "$(mktemp -d "${TMPDIR:-/tmp}/stellar-XXXXXXX")"
echo "Working in: $(pwd)"

git clone "$repo_url" stellar-distance
cd stellar-distance

if command -v uv >/dev/null 2>&1; then
    uv venv .venv
    . .venv/bin/activate
    uv pip install -r requirements.txt
else
    python3 -m venv .venv
    . .venv/bin/activate
    pip install -r requirements.txt
fi

make
make test

echo "=== PASSED: reproduced from scratch ==="
