import csv

INPUT_FILE = "students.csv"
OUTPUT_FILE = "cleaned_students.csv"
REPORT_FILE = "report.txt"


def clean_students(input_file):
    cleaned = []
    skipped = 0

    with open(input_file, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row.get("name", "").strip().title()
            mark_text = row.get("marks", "").strip()

            if not name:
                skipped += 1
                continue

            try:
                marks = float(mark_text)
            except ValueError:
                skipped += 1
                continue

            if not 0 <= marks <= 100:
                skipped += 1
                continue

            cleaned.append({"name": name, "marks": marks})

    return cleaned, skipped


def save_cleaned_data(rows, output_file):
    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "marks"])
        writer.writeheader()
        writer.writerows(rows)


def create_report(rows, skipped, report_file):
    if rows:
        marks = [row["marks"] for row in rows]
        average = sum(marks) / len(marks)
        highest = max(marks)
        lowest = min(marks)

        report = (
            "STUDENT DATA CLEANING REPORT\n"
            "----------------------------\n"
            f"Valid students: {len(rows)}\n"
            f"Skipped rows: {skipped}\n"
            f"Average marks: {average:.2f}\n"
            f"Highest marks: {highest:g}\n"
            f"Lowest marks: {lowest:g}\n"
        )
    else:
        report = (
            "STUDENT DATA CLEANING REPORT\n"
            "----------------------------\n"
            "No valid student records found.\n"
            f"Skipped rows: {skipped}\n"
        )

    with open(report_file, "w", encoding="utf-8") as file:
        file.write(report)

    print(report)


def main():
    try:
        rows, skipped = clean_students(INPUT_FILE)
        save_cleaned_data(rows, OUTPUT_FILE)
        create_report(rows, skipped, REPORT_FILE)
        print(f"Cleaned data saved to {OUTPUT_FILE}")
        print(f"Report saved to {REPORT_FILE}")
    except FileNotFoundError:
        print(f"Error: {INPUT_FILE} was not found. Keep it in the same folder.")


if __name__ == "__main__":
    main()
