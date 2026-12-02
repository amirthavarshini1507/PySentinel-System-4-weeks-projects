import argparse 

from checks import (
    DiskSpaceCheck,
    FolderSizeCheck,
    LargeFileCheck,
    FileAgeCheck
)
from config import load_config
from history import save_history, load_history


def display_results(results):
    print("\n===== PySentinel Monitor =====\n")

    for result in results:
        status = result["status"]

        if status == "OK":
            color = "\033[92m"
        elif status == "WARN":
            color = "\033[93m"
        else:
            color = "\033[91m"

        reset = "\033[0m"

        print(
            f'{result["name"]}: '
            f'{color}{status}{reset} - '
            f'{result["detail"]}'
        )


def run_monitor():
    config = load_config()
    checks = [
        DiskSpaceCheck(
            config["disk_path"],
            config["min_free_percent"]
        )
    ]

    for folder in config["watch_folders"]:
        checks.append(
            FolderSizeCheck(folder, config["max_folder_mb"])
        )
        checks.append(
            LargeFileCheck(folder, config["max_file_mb"])
        )

    results = [check.run() for check in checks]

    display_results(results)
    save_history(results)


def show_summary():
    history = load_history()
    failure_count = 0

    for record in history:
        for result in record["results"]:
            if result["status"] == "FAIL":
                failure_count += 1

    print("\n===== PySentinel Summary =====")
    print(f"Total runs: {len(history)}")
    print(f"Total failures: {failure_count}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--summary",
        action="store_true",
        help="Show monitoring history summary"
    )

    args = parser.parse_args()

    if args.summary:
        show_summary()
    else:
        run_monitor()