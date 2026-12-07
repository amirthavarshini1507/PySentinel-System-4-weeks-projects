
# ==========================================
# PySentinel - Website Uptime Monitor
# Week 3 Python Internship Project
# ==========================================

# Import required libraries
import requests
import time


# Create WebsiteCheck class
class WebsiteCheck:

    # Constructor to initialize website URL
    def __init__(self, url):

        self.url = url

        self.timeout = 5

        self.slow_threshold = 2000


    # Function to check website availability
    def run(self):

        # Record starting time
        start_time = time.perf_counter()

        # Default values
        status_code = ""
        status = "FAIL"
        detail = ""
        response_time = 0

        try:

            # Send HTTP GET request
            response = requests.get(
                self.url,
                timeout=self.timeout
            )

            # Calculate response time in milliseconds
            end_time = time.perf_counter()

            response_time = (
                end_time - start_time
            ) * 1000

            # Get HTTP status code
            status_code = response.status_code

            # Check HTTP response status
            if 200 <= status_code < 300:

                # Check whether website is slow
                if response_time > self.slow_threshold:

                    status = "WARN"

                    detail = (
                        "Website is working but response is slow"
                    )

                else:

                    status = "OK"

                    detail = (
                        "Website is working successfully"
                    )

            else:

                # Handle unsuccessful HTTP status
                status = "FAIL"

                detail = (
                    f"HTTP Error: {status_code}"
                )

        # Handle request timeout error
        except requests.exceptions.Timeout:

            end_time = time.perf_counter()

            response_time = (
                end_time - start_time
            ) * 1000

            status = "FAIL"

            detail = (
                "Request timed out after 5 seconds"
            )

        # Handle connection failure
        except requests.exceptions.ConnectionError:

            end_time = time.perf_counter()

            response_time = (
                end_time - start_time
            ) * 1000

            status = "FAIL"

            detail = (
                "Unable to connect to website"
            )

        # Handle other request-related errors
        except requests.exceptions.RequestException as error:

            end_time = time.perf_counter()

            response_time = (
                end_time - start_time
            ) * 1000

            status = "FAIL"

            detail = (
                f"Request Error: {error}"
            )

        # Return monitoring result
        return {

            "url": self.url,

            "status_code": status_code,

            "response_ms": round(
                response_time, 2
            ),

            "status": status,

            "detail": detail

        }


# ==========================================
# End of WebsiteCheck Module
# ==========================================

# Test the WebsiteCheck class

if __name__ == "__main__":

    print("\n🚀 PySentinel Website Check Started")
    print("=" * 50)

    test_url = "https://www.google.com"

    checker = WebsiteCheck(test_url)

    result = checker.run()

    print("🌐 Website:", result["url"])
    print("📊 Status Code:", result["status_code"])
    print("⚡ Response Time:", result["response_ms"], "ms")
    print("✅ Status:", result["status"])
    print("📝 Details:", result["detail"])

    print("=" * 50)
    print("🎉 Website Check Completed!")
