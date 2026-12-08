#!/bin/bash
set -euo pipefail

version=$(awk '/^Version:/ { print $2; exit }' python-jsonschema-rs.spec)
url="https://github.com/Stranger6667/jsonschema/archive/refs/tags/python-v${version}.tar.gz"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

curl -fSL "$url" | tar -xz -C "$tmp" --strip-components=3 \
    "jsonschema-python-v${version}/crates/jsonschema-py/tests-py"

cat <<'EOF' > "$tmp/tests-py/conftest.py"
import pytest, jsonschema_rs

@pytest.fixture
def backend():
    return jsonschema_rs
EOF

tar -C "$tmp" -cJf "tests-py-${version}.tar.xz" tests-py
