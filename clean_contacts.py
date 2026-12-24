#!/usr/bin/env python3
"""Clean a messy contacts CSV.

Reads name/phone/email rows, trims whitespace, standardises Zimbabwe
phone numbers to +263 format, lower-cases emails, drops exact duplicates
(same phone or same email), and writes a cleaned CSV plus a short summary.

Usage:
    python3 clean_contacts.py sample/messy_contacts.csv cleaned.csv
"""

import csv
import re
import sys
from pathlib import Path


def clean_name(raw: str) -> str:
    # Collapse extra spaces, then Title Case each word.
    return " ".join(raw.strip().split()).title()


def clean_phone(raw: str) -> str:
    digits = re.sub(r"\D", "", raw)
    if digits.startswith("263"):
        digits = digits[3:]
    if digits.startswith("0"):
        digits = digits[1:]
    if len(digits) != 9:
        return ""  # Not a recognisable Zimbabwe mobile number.
    return f"+263 {digits[0:3]} {digits[3:6]} {digits[6:9]}"


def clean_email(raw: str) -> str:
    email = raw.strip().lower()
    return email if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email) else ""


def clean_rows(rows):
    cleaned, seen_phones, seen_emails = [], set(), set()
    stats = {"read": 0, "kept": 0, "duplicates": 0, "invalid": 0}
    for row in rows:
        stats["read"] += 1
        name = clean_name(row.get("name", ""))
        phone = clean_phone(row.get("phone", ""))
        email = clean_email(row.get("email", ""))
        if not name or (not phone and not email):
            stats["invalid"] += 1
            continue
        if (phone and phone in seen_phones) or (email and email in seen_emails):
            stats["duplicates"] += 1
            continue
        if phone:
            seen_phones.add(phone)
        if email:
            seen_emails.add(email)
        cleaned.append({"name": name, "phone": phone, "email": email})
        stats["kept"] += 1
    return cleaned, stats


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 1
    source, target = Path(argv[1]), Path(argv[2])
    with source.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    cleaned, stats = clean_rows(rows)
    with target.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["name", "phone", "email"])
        writer.writeheader()
        writer.writerows(cleaned)
    print(
        f"Read {stats['read']} rows, kept {stats['kept']}, "
        f"removed {stats['duplicates']} duplicates, "
        f"skipped {stats['invalid']} invalid. Wrote {target}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
