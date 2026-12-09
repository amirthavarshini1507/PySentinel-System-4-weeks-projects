
import json
import time
import argparse
import logging
import threading
import webbrowser

from pathlib import Path

from website_check import WebsiteCheck
from alert_manager import AlertTracker
from report import generate_status_page
from app import app


BASE_DIR = Path(__file__).resolve().parent

logging.basicConfig(
    filename=BASE_DIR / "alerts.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


def load_config():

    config_path = BASE_DIR / "config.json"

    with open(config_path, "r", encoding="utf-8") as file:
        return json.load(file)


def start_dashboard():

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )


def run_monitoring(every):

    config = load_config()

    sites = config["sites"]
    timeout = config.get("timeout", 10)
    threshold = config.get("alert_threshold", 2)

    tracker = AlertTracker(threshold)

    print("====================================")
    print("       PySentinel Monitoring")
    print("====================================")

    print("Starting Flask Dashboard...")

    dashboard_thread = threading.Thread(
        target=start_dashboard,
        daemon=True
    )

    dashboard_thread.start()

    time.sleep(2)

    webbrowser.open("http://127.0.0.1:5000")

    print("Dashboard: http://127.0.0.1:5000")
    print("Press Ctrl+C to stop monitoring.\n")

    try:

        while True:

            results = []

            print("\n--- Monitoring Round ---")

            for site in sites:

                checker = WebsiteCheck(
                    site["name"],
                    site["url"],
                    timeout
                )

                result = checker.run()
                logging.info(
    f"CHECKED | {result['name']} | "
    f"Status: {'UP' if result['is_up'] else 'DOWN'} | "
    f"Response: {result['response_time']} sec"
)

                results.append(result)

                if result["is_up"]:

                    print(
                        f"{result['name']}: UP "
                        f"({result['status_code']})"
                    )

                else:

                    print(
                        f"{result['name']}: DOWN "
                        f"({result['error']})"
                    )

                alert_message = tracker.record(
                    result["name"],
                    result["is_up"]
                )

                if alert_message:

                    print(alert_message)
                    logging.info(alert_message)

            html_file = generate_status_page(
                results,
                str(BASE_DIR / "status.html")
            )

            print("\nDashboard updated:", html_file)

            print(f"Next check in {every} seconds.")

            time.sleep(every)

    except KeyboardInterrupt:

        print("\nPySentinel monitoring stopped.")
        print("Thank you for using PySentinel!")


def main():

    parser = argparse.ArgumentParser(
        description="PySentinel Website Monitoring Tool"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    watch_parser = subparsers.add_parser(
        "watch",
        help="Start automatic website monitoring"
    )

    watch_parser.add_argument(
        "--every",
        type=int,
        default=60,
        help="Monitoring interval in seconds"
    )

    args = parser.parse_args()

    if args.command == "watch":

        if args.every < 1:
            parser.error("--every must be at least 1 second")

        run_monitoring(args.every)


if __name__ == "__main__":
    main()
