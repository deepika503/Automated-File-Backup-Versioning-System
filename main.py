from logger import setup_logger
from monitor import start_monitoring
import os

SOURCE_FOLDER = "source_folder"
BACKUP_FOLDER = "backup_folder"

def setup_folders():
    if not os.path.exists(SOURCE_FOLDER):
        os.makedirs(SOURCE_FOLDER)

    if not os.path.exists(BACKUP_FOLDER):
        os.makedirs(BACKUP_FOLDER)

def main():
    print("🚀 Starting Backup System...\n")

    setup_logger()   # 🔥 Initialize logging
    setup_folders()

    start_monitoring(SOURCE_FOLDER)

if __name__ == "__main__":
    main()