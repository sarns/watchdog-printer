import os
import time
import subprocess
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

WATCHED_FOLDER = r"C:\Users\sarns\Downloads"  # Change this to your folder
SUMATRA_PATH = r"C:\Users\sarns\AppData\Local\SumatraPDF\SumatraPDF.exe"  # Path to SumatraPDF

def wait_for_file_ready(filepath, timeout=10):
    for _ in range(timeout):
        try:
            with open(filepath, "rb") as f:
                f.read()
            return True
        except:
            time.sleep(1)
    return False

class PDFHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        if event.src_path.lower().endswith(".pdf"):
            filepath = os.path.abspath(event.src_path)
            print(f"Detected new PDF: {filepath}")
            if wait_for_file_ready(filepath):
                self.print_pdf(filepath)

    def print_pdf(self, filepath):
        try:
            subprocess.run(
                [SUMATRA_PATH, "-print-to-default", filepath],
                check=True
            )
            print(f"Printed: {filepath}")
        except subprocess.CalledProcessError as e:
            print(f"Failed to print {filepath}: {e}")

if __name__ == "__main__":
    event_handler = PDFHandler()
    observer = Observer()
    observer.schedule(event_handler, WATCHED_FOLDER, recursive=False)
    observer.start()
    print(f"Watching folder: {WATCHED_FOLDER}")
    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
