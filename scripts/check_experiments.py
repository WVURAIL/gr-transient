#!/usr/bin/env python3
"""Check archived sources and recording structure without running historical code."""

from collections import defaultdict
from hashlib import sha256
import json
import math
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1] / "reference" / "experiments"


def verify_file(entry, data):
    if len(data) != entry["size"] or sha256(data).hexdigest() != entry["sha256"]:
        raise ValueError(f"Changed original: {entry['original']}")
    if entry["original"].endswith(".ipynb"):
        cells = json.loads(data)["cells"]
        outputs = sum(len(cell.get("outputs", [])) for cell in cells)
        if (len(cells), outputs) != (entry["cells"], entry["outputs"]):
            raise ValueError(f"Check notebook inventory for {entry['member']}")


def verify_archives():
    catalog = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    groups = defaultdict(list)
    for item in catalog["files"]:
        if "member" in item:
            groups[item["location"]].append(item)
        else:
            verify_file(item, (ROOT / item["location"]).read_bytes())
    if set(groups) != set(catalog["archives"]):
        raise ValueError("Download list and manifest disagree")
    for name, entries in groups.items():
        archive = ROOT / name
        if sha256(archive.read_bytes()).hexdigest() != catalog["archives"][name]:
            raise ValueError(f"Changed download: {name}")
        with ZipFile(archive) as z:
            if json.loads(z.read("manifest.json")) != entries:
                raise ValueError(f"Manifest mismatch in {name}")
            for entry in entries:
                verify_file(entry, z.read(entry["member"]))
    print(f"Verified {len(catalog['files'])} originals, including {len(groups)} ZIP downloads.")


def record(name):
    fields, rows = {}, []
    for line in (ROOT / "records" / name).read_text(encoding="ascii").splitlines():
        if line.startswith("#"):
            key, sep, value = line[1:].partition("=")
            if sep:
                fields[key.strip()] = value.strip()
        elif line.strip():
            rows.append([float(value) for value in line.split()])
    if not all(math.isfinite(value) for row in rows for value in row):
        raise ValueError(f"Nonfinite value in {name}")
    return fields, rows


def verify_records():
    event, iq = record("21-02-01T150541_807.eve")
    _, log = record("Event-21-02-01.log")
    if len(iq) != int(event["NSAMPLES"]) or any(len(row) != 2 for row in iq):
        raise ValueError("Check the I/Q sample count and shape")
    # Rows with ten fields carry event statistics. Six-field rows are status reports.
    matches = [row for row in log if len(row) == 10 and row[0] == float(event["EMJD"])]
    if len(matches) != 1:
        raise ValueError("Expected one matching event time in the log")
    row = matches[0]
    if [round(float(event[key]), 6) for key in ("EPEAK", "ERMS")] != row[6:8]:
        raise ValueError("Event and log statistics differ at log precision")
    grids = []
    for filename in ("Hot.hot", "Cold.ast"):
        header, spectra = record(filename)
        if len(spectra) != int(header["NCHAN"]) or any(
            len(line) != 3 or line[0] != i for i, line in enumerate(spectra)
        ):
            raise ValueError(f"Check channel indices and count in {filename}")
        grids.append([line[1] for line in spectra])
    if grids[0] != grids[1]:
        raise ValueError("Hot and cold spectra have different frequency grids")
    print(f"Matched {len(iq)} I/Q pairs to log event {int(row[8])} at MJD {event['EMJD']}.")
    print(f"Hot and cold reference spectra share {len(grids[0])} channel frequencies.")


if __name__ == "__main__":
    verify_archives()
    verify_records()
