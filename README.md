# Data Cleaning Tool

A small Python tool that cleans a messy contacts CSV — the kind of list a
small shop, church or group keeps in Excel or WhatsApp exports.

## What it does
- Trims extra whitespace and standardises names to Title Case
- Converts Zimbabwe phone numbers (`0772 123456`, `+263772123456`) to one
  format: `+263 772 123 456`
- Lower-cases emails and rejects ones that are not valid addresses
- Removes duplicates matched by phone number or email
- Prints a summary: rows read, kept, duplicates removed, invalid skipped

## Run it
```bash
python3 clean_contacts.py sample/messy_contacts.csv cleaned.csv
```

Input columns: `name,phone,email`. Output: a new CSV — the original file
is never changed. All sample data is dummy data.

## Why I built it
Small businesses lose money and time to duplicate, inconsistent lists.
This is the scripted version of the data-cleaning service I offer locally:
same checks, repeatable in seconds.

## Stack
Python 3, standard library only (`csv`, `re`, `pathlib`).
