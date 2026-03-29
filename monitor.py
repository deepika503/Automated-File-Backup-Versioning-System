from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time
from backup_manager import backup_file

class FileMonitorHandler(FileSystemEventHandler):

    def on_created(self, event):
        if not event.is_directory:
            print(f"🆕 File created: {event.src_path}")
            backup_file(event.src_path)

    def on_modified(self, event):
        if not event.is_directory:
            print(f"✏️ File modified: {event.src_path}")
            backup_file(event.src_path)

def start_monitoring(path_to_watch):
    event_handler = FileMonitorHandler()
    observer = Observer()
    
    observer.schedule(event_handler, path=path_to_watch, recursive=True)
    observer.start()

    print(f" Monitoring started on: {path_to_watch}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print(" Monitoring stopped.")

    observer.join()