"""Read the two pinned datasets as integer coefficient lists in ascending order."""
import csv
from hashlib import sha256
import re

SMALL_SHA = "797a2b294bd36403bf5fd814922ec9b3e3f20c24096b2ae1281b416029470b9b"



def mossinghoff(path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != SMALL_SHA:
        raise ValueError("Wrong input file or line endings")
    rows = []
    for line, text in enumerate(raw.decode("utf-8").splitlines(), 1):
        if not re.match(r"^\s*\d+\s+1\.", text):
            continue
        data = text.split()
        d = int(data[0])
        half = list(map(int, data[3:]))
        coefficients = half + half[-2::-1]
        if len(coefficients) != d+1 or half[0] != 1 or d % 2:
            raise ValueError(f"Bad row at {line}")
        rows.append((line, d, coefficients))
    if len(rows) != 10236:
        raise ValueError("Unexpected row count")
    return rows


LARGE_SHA = "f39eb0fddf4d4c1d46e1f861b9e469b618732698b6f031ab1151f40c9dddd1ae"


def high_degree(path):
    if sha256(path.read_bytes()).hexdigest() != LARGE_SHA:
        raise ValueError("Check input version and line endings")
    rows = []
    with path.open(newline="") as stream:
        for i, row in enumerate(csv.DictReader(stream), 2):
            d = int(row["degree"])
            if d != 10 + 2 * (i - 2):
                raise ValueError(f"Unexpected degree on row {i}")
            poly = row["polynomial"].replace(" ", "")
            terms = re.split(r"(?=[+-])", poly)
            coeff = [0] * (d + 1)
            for term in terms:
                match = re.fullmatch(r"([+-]?)([0-9]*)(x(?:\^([0-9]+))?)?", term)
                if not match or not (match[2] or match[3]):
                    raise ValueError(f"Unexpected term on row {i}")
                n = int(match[4]) if match[4] else int(bool(match[3]))
                if coeff[n]:
                    raise ValueError("Repeated exponent")
                coeff[n] = (-1 if match[1] == "-" else 1) * int(match[2] or "1")
            if coeff[0] != 1 or coeff != coeff[::-1]:
                raise ValueError("Expected monic reciprocal polynomial")
            rows.append((i, d, coeff))
    if len(rows) != 996:
        raise ValueError("Expected one row in every even degree from 10 to 2000")
    return rows
