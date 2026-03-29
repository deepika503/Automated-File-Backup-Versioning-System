import os
import shutil
from versioning import get_versioned_filename
from hash_utils import get_file_hash
from logger import log_success, log_error

BACKUP_FOLDER = "backup_folder"
file_hashes = {}

def backup_file(file_path):
    try:
        # Step 1: Generate original file hash
        original_hash = get_file_hash(file_path)

        if original_hash is None:
            return

        # Step 2: Duplicate detection
        if file_path in file_hashes:
            if file_hashes[file_path] == original_hash:
                print(" Duplicate detected, skipping backup.")
                log_success(f"Duplicate skipped: {file_path}")
                return

        # Step 3: Update stored hash
        file_hashes[file_path] = original_hash

        # Step 4: Create versioned filename
        original_name = os.path.basename(file_path)
        versioned_name = get_versioned_filename(original_name)

        backup_path = os.path.join(BACKUP_FOLDER, versioned_name)

        # Step 5: Copy file
        shutil.copy2(file_path, backup_path)

        # Step 6: Verify integrity ( NEW)
        backup_hash = get_file_hash(backup_path)

        if original_hash == backup_hash:
            print(f" Backup verified: {backup_path}")
            log_success(f"Backup verified: {backup_path}")
        else:
            print(f" Integrity check failed: {backup_path}")
            log_error(f"Integrity failed for: {backup_path}")

    except Exception as e:
        print(f" Backup failed: {e}")
        log_error(f"Backup failed for {file_path}: {e}")