import shutil
import os
import time

class Check:
    def __init__(self, name):
        self.name = name

    def run(self):
        raise NotImplementedError("Subclasses must implement run()")


class DiskSpaceCheck(Check):
    def __init__(self, path, min_free_percent):
        super().__init__("Disk Space")
        self.path = path
        self.min_free_percent = min_free_percent

    def run(self):
        try:
            total, used, free = shutil.disk_usage(self.path)
            free_percent = (free / total) * 100

            if free_percent < self.min_free_percent:
                status = "FAIL"
            elif free_percent < self.min_free_percent + 10:
                status = "WARN"
            else:
                status = "OK"

            return {
                "name": self.name,
                "status": status,
                "detail": f"Free space: {free_percent:.2f}%"
            }

        except Exception as e:
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": str(e)
            }


class FolderSizeCheck(Check):
    def __init__(self, folder, max_folder_mb):
        super().__init__("Folder Size")
        self.folder = folder
        self.max_folder_mb = max_folder_mb

    def run(self):
        try:
            total_size = 0

            for root, dirs, files in os.walk(self.folder):
                for file in files:
                    path = os.path.join(root, file)
                    try:
                        total_size += os.path.getsize(path)
                    except OSError:
                        continue

            size_mb = total_size / (1024 * 1024)

            if size_mb > self.max_folder_mb:
                status = "FAIL"
            elif size_mb > self.max_folder_mb * 0.8:
                status = "WARN"
            else:
                status = "OK"

            return {
                "name": self.name,
                "status": status,
                "detail": f"Folder size: {size_mb:.2f} MB"
            }

        except Exception as e:
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": str(e)
            }


class LargeFileCheck(Check):
    def __init__(self, folder, max_file_mb):
        super().__init__("Large File")
        self.folder = folder
        self.max_file_mb = max_file_mb

    def run(self):
        try:
            large_files = []

            for root, dirs, files in os.walk(self.folder):
                for file in files:
                    path = os.path.join(root, file)
                    try:
                        size_mb = os.path.getsize(path) / (1024 * 1024)
                        if size_mb > self.max_file_mb:
                            large_files.append(file)
                    except OSError:
                        continue

            status = "WARN" if large_files else "OK"

            return {
                "name": self.name,
                "status": status,
                "detail": f"Large files found: {len(large_files)}"
            }

        except Exception as e:
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": str(e)
            }
class FileAgeCheck(Check):
    def __init__(self, folder, max_age_days=30):
        super().__init__("File Age")
        self.folder = folder
        self.max_age_days = max_age_days

    def run(self):
        try:
            old_files = []
            current_time = time.time()
            limit = self.max_age_days * 24 * 60 * 60

            for root, dirs, files in os.walk(self.folder):
                for file in files:
                    path = os.path.join(root, file)
                    age = current_time - os.path.getmtime(path)

                    if age > limit:
                        old_files.append(file)

            status = "WARN" if old_files else "OK"

            return {
                "name": self.name,
                "status": status,
                "detail": f"Old files found: {len(old_files)}"
            }

        except OSError as error:
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": str(error)
            }