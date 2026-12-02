"""
PySentinel - Professional System Health Monitor
SkillMe Remote Python Internship | Week 1

Features:
- Disk usage monitoring
- Folder size analysis
- Top 10 largest files
- File extension analytics
- Storage health alerts
- Timestamped health logging

Uses Python standard library only.
"""

import os
import shutil
import heapq
from pathlib import Path
from datetime import datetime
from collections import Counter


# ---------------- CONFIGURATION ----------------

APP_NAME = "PySentinel"
VERSION = "1.0"
TOP_FILES = 10
LOG_FILE = Path(__file__).resolve().parent / "health_log.txt"


# ---------------- HELPER FUNCTIONS ----------------

def human_size(num_bytes):
    """Convert bytes into readable storage units."""

    size = float(num_bytes)
    units = ["B", "KB", "MB", "GB", "TB"]

    for unit in units:
        if size < 1024 or unit == "TB":
            return f"{size:.2f} {unit}"
        size /= 1024

    return f"{size:.2f} TB"


def disk_usage(path):
    """Return total, used and free disk space in GB."""

    usage = shutil.disk_usage(path)

    return (
        usage.total / (1024 ** 3),
        usage.used / (1024 ** 3),
        usage.free / (1024 ** 3)
    )


# ---------------- FILE ANALYSIS ----------------

def folder_size(path):
    """Calculate total folder size and number of readable files."""

    total_size = 0
    file_count = 0

    def handle_walk_error(error):
        print(f"[WARNING] Cannot access: {error.filename}")

    for root, dirs, files in os.walk(
        path,
        onerror=handle_walk_error,
        followlinks=False
    ):
        for filename in files:
            file_path = os.path.join(root, filename)

            try:
                size = os.path.getsize(file_path)
                total_size += size
                file_count += 1

            except (PermissionError, FileNotFoundError, OSError):
                continue

    return total_size, file_count


def largest_files(path, n=TOP_FILES):
    """Find the n largest accessible files."""

    largest = []

    def handle_walk_error(error):
        print(f"[WARNING] Cannot access: {error.filename}")

    for root, dirs, files in os.walk(
        path,
        onerror=handle_walk_error,
        followlinks=False
    ):
        for filename in files:
            file_path = os.path.join(root, filename)

            try:
                size = os.path.getsize(file_path)
                largest.append((size, file_path))

            except (PermissionError, FileNotFoundError, OSError):
                continue

    return heapq.nlargest(n, largest, key=lambda item: item[0])


def extension_analytics(path):
    """Count accessible files according to their extensions."""

    extensions = Counter()

    def handle_walk_error(error):
        print(f"[WARNING] Cannot access: {error.filename}")

    for root, dirs, files in os.walk(
        path,
        onerror=handle_walk_error,
        followlinks=False
    ):
        for filename in files:
            try:
                extension = Path(filename).suffix.lower()

                if not extension:
                    extension = "[No extension]"

                extensions[extension] += 1

            except (PermissionError, OSError):
                continue

    return extensions


# ---------------- DASHBOARD DISPLAY ----------------

def print_header():
    """Display the application header."""

    print("\n" + "=" * 65)
    print("              PySentinel v1.0")
    print("        SYSTEM HEALTH MONITOR")
    print("=" * 65)

    print(" Report generated:", datetime.now().strftime(
        "%d-%m-%Y | %I:%M:%S %p"
    ))

    print("-" * 65)


def print_disk_report(path):
    """Display disk storage information."""

    total, used, free = disk_usage(path)

    used_percent = (used / total * 100) if total else 0
    free_percent = (free / total * 100) if total else 0

    print("\n[1] DISK STORAGE REPORT")
    print("-" * 65)

    print(f" Total Storage : {human_size(total * 1024 ** 3)}")
    print(f" Used Storage  : {human_size(used * 1024 ** 3)}")
    print(f" Free Storage  : {human_size(free * 1024 ** 3)}")
    print(f" Used Space    : {used_percent:.2f}%")
    print(f" Free Space    : {free_percent:.2f}%")

    if free_percent < 10:
        status = "CRITICAL - Low disk space"
    elif free_percent < 20:
        status = "WARNING - Storage running low"
    else:
        status = "HEALTHY - Sufficient free space"

    print(f" Health Status : {status}")

    return free_percent


def print_folder_report(path):
    """Display folder size and file count."""

    total_size, file_count = folder_size(path)

    print("\n[2] FOLDER ANALYSIS")
    print("-" * 65)

    print(f" Scanned Folder : {path}")
    print(f" Total Files    : {file_count}")
    print(f" Folder Size    : {human_size(total_size)}")

    return total_size


def print_largest_files(path):
    """Display the largest files."""

    files = largest_files(path, TOP_FILES)

    print("\n[3] TOP 10 LARGEST FILES")
    print("-" * 65)

    if not files:
        print(" No accessible files found.")
        return

    for index, (size, filepath) in enumerate(files, start=1):
        print(
            f" {index:02d}. {human_size(size):>12} | {filepath}"
        )


def print_extension_report(path):
    """Display file extension statistics."""

    extensions = extension_analytics(path)

    print("\n[4] FILE EXTENSION ANALYTICS")
    print("-" * 65)

    if not extensions:
        print(" No accessible files found.")
        return

    for extension, count in extensions.most_common(10):
        print(f" {extension:<20} : {count} files")


# ---------------- LOGGING ----------------

def save_log(free_percent, folder_bytes):
    """Append exactly one summary line per successful run."""

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_entry = (
        f"{timestamp} | "
        f"Free Disk: {free_percent:.2f}% | "
        f"Folder Size: {human_size(folder_bytes)}\n"
    )

    with open(LOG_FILE, "a", encoding="utf-8") as log:
        log.write(log_entry)


# ---------------- MAIN PROGRAM ----------------

def main():

    print_header()

    folder_input = input(
        "\n Enter folder path to scan (Press Enter for current folder): "
    ).strip()

    if folder_input:
        selected_path = Path(folder_input).expanduser()
    else:
        selected_path = Path.cwd()

    try:
        selected_path = selected_path.resolve(strict=True)
    except (OSError, RuntimeError):
        print("\n[ERROR] The specified folder does not exist.")
        return

    if not selected_path.is_dir():
        print("\n[ERROR] Please enter a valid folder path.")
        return

    try:
        free_percent = print_disk_report(selected_path)

        folder_bytes = print_folder_report(selected_path)

        print_largest_files(selected_path)

        print_extension_report(selected_path)

        save_log(free_percent, folder_bytes)

        print("\n" + "=" * 65)
        print("             SYSTEM REPORT COMPLETED")
        print("=" * 65)
        print(f" Log File: {LOG_FILE}")
        print(" Status: Report successfully saved.")
        print("=" * 65 + "\n")

    except PermissionError:
        print("\n[ERROR] Permission denied while accessing the folder.")

    except OSError as error:
        print(f"\n[ERROR] System operation failed: {error}")


if __name__ == "__main__":
    main()
