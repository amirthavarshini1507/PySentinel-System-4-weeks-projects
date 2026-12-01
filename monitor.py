import os
import shutil
from datetime import datetime

def human_size(size):
    for unit in ["B", "KB", "MB", "GB"]:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024
    return f"{size:.2f} TB"


def folder_size(path):
    total = 0
    count = 0
    for root, dirs, files in os.walk(path):
        for file in files:
            try:
                total += os.path.getsize(os.path.join(root, file))
                count += 1
            except OSError:
                pass
    return total, count


def largest_files(path):
    files_list = []
    for root, dirs, files in os.walk(path):
        for file in files:
            try:
                full_path = os.path.join(root, file)
                files_list.append((os.path.getsize(full_path), file))
            except OSError:
                pass
    return sorted(files_list, reverse=True)[:5]


def main():
    print("\n" + "=" * 45)
    print("       PySentinel - Storage Monitor")
    print("=" * 45)

    path = input("Enter folder path (Enter = current): ").strip()
    path = os.path.abspath(path or ".")

    if not os.path.isdir(path):
        print("\nInvalid folder path!")
        return

    disk = shutil.disk_usage(path)
    size, count = folder_size(path)
    free_percent = disk.free / disk.total * 100

    print("\n        SYSTEM HEALTH REPORT")
    print("-" * 45)
    print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M"))
    print("Total Disk :", human_size(disk.total))
    print("Free Disk  :", human_size(disk.free))
    print("Folder Size:", human_size(size))
    print("File Count :", count)

    print("\nTOP 5 LARGEST FILES")
    print("-" * 45)

    for i, (file_size, name) in enumerate(largest_files(path), 1):
        print(f"{i}. {name} - {human_size(file_size)}")

    status = "HEALTHY" if free_percent >= 20 else "LOW STORAGE"
    print("\nStorage Status:", status)

    with open("health_log.txt", "a", encoding="utf-8") as log:
        log.write(
            f"{datetime.now()} | Free: {free_percent:.2f}% | "
            f"Folder: {human_size(size)}\n"
        )

    print("\nReport saved successfully!")
    print("=" * 45)


if __name__ == "__main__":
    main()