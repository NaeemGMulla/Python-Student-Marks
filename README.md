# Python Data Cleaning and Report Tool

A beginner-friendly Python mini project that cleans student data from a CSV file and creates a simple marks report.

## Features

- Reads student names and marks from `students.csv`.
- Removes extra spaces from names.
- Converts names to Title Case.
- Skips empty names, non-numeric marks, and marks outside 0–100.
- Saves valid records to `cleaned_students.csv`.
- Creates `report.txt` with the number of valid/skipped rows, average, highest, and lowest marks.

## Requirements

- Python 3
- No external libraries are required.

## How to run

Keep `data_cleaning_tool.py` and `students.csv` in the same folder, then run:

```bash
python data_cleaning_tool.py
```

The program creates `cleaned_students.csv` and `report.txt`.

## Sample input

The included `students.csv` contains both valid and invalid rows so you can see the cleaning process.

## Project files

- `data_cleaning_tool.py` — main Python program
- `students.csv` — sample input data
- `cleaned_students.csv` — generated cleaned data
- `report.txt` — generated summary report
