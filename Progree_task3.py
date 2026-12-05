import argparse
import csv
import re
import shutil
from datetime import datetime
from pathlib import Path

# ---------------------------------------------------------------
# 1. SETTINGS
# ---------------------------------------------------------------

# Which extension goes to which folder
CATEGORIES = {
    "Images":    [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".pptx", ".xlsx"],
    "Logs":      [".txt", ".log"],
    "Data":      [".csv", ".json", ".xml"],
    "Code":      [".py", ".cpp", ".java", ".html", ".css", ".js"],
    "Archives":  [".zip", ".rar", ".7z"],
}
OTHER_FOLDER = "Others"  # for any extension not listed above

# Regex patterns we want to find inside the logs
PATTERNS = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "transaction_id": re.compile(r"\b(?:TXN|TRX)[-_]?\d{5,}\b", re.IGNORECASE),
}

CSV_NAME = "master_report.csv"


# ---------------------------------------------------------------
# 2. SORT FILES INTO SUBFOLDERS
# ---------------------------------------------------------------

def get_category(extension):
    """Return the folder name for a file extension."""
    extension = extension.lower()
    for folder, extensions in CATEGORIES.items():
        if extension in extensions:
            return folder
    return OTHER_FOLDER


def unique_path(path):
    """If a file with the same name exists, add _1, _2 ... to the name."""
    counter = 1
    new_path = path
    while new_path.exists():
        new_path = path.with_name(f"{path.stem}_{counter}{path.suffix}")
        counter += 1
    return new_path


def organize_files(folder):
    """Move every file in the folder into its category subfolder."""
    moved = 0
    for item in folder.iterdir():
        # skip folders, this script, and the report file
        if item.is_dir() or item.name in (Path(__file__).name, CSV_NAME):
            continue

        target_folder = folder / get_category(item.suffix)
        target_folder.mkdir(exist_ok=True)

        shutil.move(str(item), str(unique_path(target_folder / item.name)))
        moved += 1

    print(f"[1/3] Sorted {moved} file(s) into subfolders.")


# ---------------------------------------------------------------
# 3. FIND TEXT PATTERNS WITH REGEX
# ---------------------------------------------------------------

def parse_logs(folder):
    """Read every file in the Logs folder and return a list of matches."""
    results = []
    logs_folder = folder / "Logs"

    if not logs_folder.exists():
        print("[2/3] No Logs folder found, nothing to parse.")
        return results

    for log_file in logs_folder.iterdir():
        # errors="ignore" stops the script from crashing on strange characters
        with open(log_file, "r", encoding="utf-8", errors="ignore") as f:
            for line_number, line in enumerate(f, start=1):
                for label, pattern in PATTERNS.items():
                    for match in pattern.findall(line):
                        results.append({
                            "source_file": log_file.name,
                            "line_number": line_number,
                            "type": label,
                            "value": match,
                        })

    print(f"[2/3] Found {len(results)} match(es) in log files.")
    return results


# ---------------------------------------------------------------
# 4. SAVE THE MASTER CSV
# ---------------------------------------------------------------

def save_csv(folder, results):
    """Write all matches into one clean CSV file."""
    csv_path = folder / CSV_NAME
    columns = ["source_file", "line_number", "type", "value", "found_at"]
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        for row in results:
            row["found_at"] = time_now
            writer.writerow(row)

    print(f"[3/3] Saved report: {csv_path}")


# ---------------------------------------------------------------
# 5. DEMO DATA (so you can test without real files)
# ---------------------------------------------------------------

def make_demo_folder(folder):
    """Create a messy folder with fake files."""
    folder.mkdir(exist_ok=True)

    (folder / "server.log").write_text(
        "2026-12-01 10:00 User ali@example.com paid, ID TXN-100234\n"
        "2026-12-01 10:05 Nothing special here\n"
        "2026-12-01 10:09 Refund for sara.khan@uni.edu.pk, ref trx_998877\n",
        encoding="utf-8",
    )
    (folder / "notes.txt").write_text(
        "Contact: support@shop.com\nOrder TXN55667788 confirmed\n",
        encoding="utf-8",
    )
    for name in ["photo1.jpg", "logo.png", "report.pdf", "slides.pptx",
                 "data.csv", "main.py", "backup.zip", "mystery.xyz"]:
        (folder / name).write_text("dummy content", encoding="utf-8")

    print(f"Demo folder created: {folder}")


# ---------------------------------------------------------------
# 6. MAIN
# ---------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Organize files and parse logs.")
    parser.add_argument("--folder", default="messy_folder", help="Folder to clean")
    parser.add_argument("--demo", action="store_true", help="Create demo files first")
    args = parser.parse_args()

    folder = Path(args.folder)

    if args.demo:
        make_demo_folder(folder)

    if not folder.is_dir():
        print(f"Folder not found: {folder}")
        return

    organize_files(folder)
    results = parse_logs(folder)
    save_csv(folder, results)


if __name__ == "__main__":
    main()