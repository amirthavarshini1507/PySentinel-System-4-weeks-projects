
# ==========================================
# PySentinel - Website Uptime Monitor
# Main Application
# Week 3 Python Internship
# ==========================================

import json
import csv
import os

from datetime import datetime
from website_check import WebsiteCheck


# ------------------------------------------
# Function 1: Load website URLs
# ------------------------------------------

def load_sites():

    try:

        with open("config.json", "r") as file:

            config = json.load(file)

        sites = config.get("sites", [])

        if not sites:
            print("⚠️ No websites found in config.json")

        return sites

    except FileNotFoundError:

        print("❌ config.json file not found!")

        return []

    except json.JSONDecodeError:

        print("❌ Invalid JSON format in config.json")

        return []


# ------------------------------------------
# Function 2: Monitor all websites
# ------------------------------------------

def monitor_websites():

    print("\n🚀 PySentinel Website Monitor Started")

    print("=" * 65)

    sites = load_sites()

    if not sites:
        print("No websites available for monitoring.")
        return

    filename = "uptime.csv"

    file_exists = os.path.exists(filename)

    # Open CSV file in append mode
    with open(
        filename,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        # Write header only when creating a new file
        if not file_exists or os.path.getsize(filename) == 0:

            writer.writerow([
                "time",
                "url",
                "status_code",
                "response_ms",
                "status",
                "detail"
            ])

        # Check each website
        for index, site in enumerate(sites, start=1):

            print(f"\n🌐 Checking Website {index}: {site}")

            checker = WebsiteCheck(site)

            result = checker.run()

            # Display results
            print("-" * 50)

            print("📊 Status Code :", result["status_code"])

            print(
                "⚡ Response Time :",
                result["response_ms"],
                "ms"
            )

            print("📌 Status       :", result["status"])

            print("📝 Details      :", result["detail"])

            # Save result to CSV
            writer.writerow([

                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),

                result["url"],

                result["status_code"],

                result["response_ms"],

                result["status"],

                result["detail"]

            ])

    print("\n" + "=" * 65)

    print("🎉 Website Monitoring Completed!")

    print("📁 Results saved in uptime.csv")

    print("=" * 65)


# ------------------------------------------
# Function 3: Generate uptime report
# ------------------------------------------

def generate_report():

    filename = "uptime.csv"

    if not os.path.exists(filename):

        print("\n❌ No monitoring data found!")

        return

    report = {}

    with open(
        filename,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            url = row["url"]

            if url not in report:

                report[url] = {

                    "total": 0,

                    "successful": 0,

                    "response_total": 0,

                    "response_count": 0

                }

            report[url]["total"] += 1

            # Count successful HTTP responses
            if row["status_code"].isdigit():

                code = int(row["status_code"])

                if 200 <= code < 300:

                    report[url]["successful"] += 1

            # Calculate response time
            try:

                response = float(row["response_ms"])

                report[url]["response_total"] += response

                report[url]["response_count"] += 1

            except (ValueError, TypeError):

                pass

    print("\n📊 WEBSITE UPTIME REPORT")

    print("=" * 65)

    for url, data in report.items():

        total = data["total"]

        successful = data["successful"]

        if total > 0:

            uptime = (successful / total) * 100

        else:

            uptime = 0

        if data["response_count"] > 0:

            average = (
                data["response_total"] /
                data["response_count"]
            )

        else:

            average = 0

        print("\n🌐 Website:", url)

        print("📈 Total Checks:", total)

        print("✅ Successful Checks:", successful)

        print("📊 Uptime:", round(uptime, 2), "%")

        print(
            "⚡ Average Response Time:",
            round(average, 2),
            "ms"
        )

        print("-" * 65)

    print("\n🎉 Report Generated Successfully!")


# ------------------------------------------
# Main Menu
# ------------------------------------------

def main():

    while True:

        print("\n")

        print("╔════════════════════════════════════╗")

        print("       🚀 PySentinel Monitor")

        print("╚════════════════════════════════════╝")

        print("\n1. 🌐 Check Websites")

        print("2. 📊 Generate Uptime Report")

        print("3. ❌ Exit")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":

            monitor_websites()

        elif choice == "2":

            generate_report()

        elif choice == "3":

            print("\n👋 Thank you for using PySentinel!")

            break

        else:

            print("\n⚠️ Invalid choice! Please enter 1, 2 or 3.")


# ------------------------------------------
# Program Execution
# ------------------------------------------

if __name__ == "__main__":

    main()


# ==========================================
# End of PySentinel Main Application
# ==========================================
