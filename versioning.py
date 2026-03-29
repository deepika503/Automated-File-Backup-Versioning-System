import os
from datetime import datetime

BACKUP_FOLDER = "backup_folder"

def get_versioned_filename(file_name):
    """
    Generates a versioned filename like:
    demo_v1_2026-03-28.txt
    """

    name, ext = os.path.splitext(file_name)

    # Get current date
    date_str = datetime.now().strftime("%Y-%m-%d")

    version = 1

    # Loop to find next version number
    while True:
        new_name = f"{name}_v{version}_{date_str}{ext}"
        full_path = os.path.join(BACKUP_FOLDER, new_name)

        if not os.path.exists(full_path):
            return new_name

        version += 1