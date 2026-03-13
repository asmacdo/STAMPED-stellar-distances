#!/usr/bin/env python3
"""Fetch nearby star parallax data from Gaia DR3 via TAP query."""

import sys
import urllib.request
import urllib.parse

GAIA_TAP_URL = "https://gea.esac.esa.int/tap-server/tap/sync"
QUERY = (
    "SELECT TOP 100 source_id, parallax "
    "FROM gaiadr3.gaia_source "
    "WHERE parallax > 10 AND parallax_error/parallax < 0.1 "
    "ORDER BY parallax DESC"
)


def fetch(output_path):
    params = urllib.parse.urlencode({
        "REQUEST": "doQuery",
        "LANG": "ADQL",
        "FORMAT": "csv",
        "QUERY": QUERY,
    })
    with urllib.request.urlopen(f"{GAIA_TAP_URL}?{params}") as resp:
        data = resp.read().decode()

    with open(output_path, "w") as f:
        f.write(data)

    n_stars = data.count("\n") - 1
    print(f"Fetched {n_stars} stars -> {output_path}")


if __name__ == "__main__":
    output = sys.argv[1] if len(sys.argv) > 1 else "raw/gaia_nearby.csv"
    fetch(output)
