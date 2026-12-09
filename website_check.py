
import requests
import time


class WebsiteCheck:

    def __init__(self, name, url, timeout=10):
        self.name = name
        self.url = url
        self.timeout = timeout

    def run(self):
        start_time = time.time()

        try:
            response = requests.get(
                self.url,
                timeout=self.timeout
            )

            response_time = round(
                time.time() - start_time, 3
            )

            return {
                "name": self.name,
                "url": self.url,
                "status_code": response.status_code,
                "response_time": response_time,
                "is_up": 200 <= response.status_code < 400,
                "error": None
            }

        except requests.RequestException as error:

            response_time = round(
                time.time() - start_time, 3
            )

            return {
                "name": self.name,
                "url": self.url,
                "status_code": None,
                "response_time": response_time,
                "is_up": False,
                "error": str(error)
            }
