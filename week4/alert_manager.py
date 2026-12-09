
class AlertTracker:

    def __init__(self, threshold=2):
        self.threshold = threshold
        self.fail_counts = {}
        self.alerted = set()

    def record(self, check_name, is_up):

        if is_up:
            self.fail_counts[check_name] = 0

            if check_name in self.alerted:
                self.alerted.remove(check_name)
                return f"RECOVERED: {check_name} is working again!"

            return None

        self.fail_counts[check_name] = (
            self.fail_counts.get(check_name, 0) + 1
        )

        if self.fail_counts[check_name] >= self.threshold:

            if check_name not in self.alerted:
                self.alerted.add(check_name)

                return (
                    f"ALERT: {check_name} failed "
                    f"{self.threshold} times in a row!"
                )

        return None
