import os
import shutil
import hashlib
import argparse
from datetime import datetime

# -------- FILE TYPE CLASSIFICATION --------
def get_category(filename):
  filename = filename.lower()
  if filename.endswith(('.jpg', '.png', '.jpeg')):
    return "Images"
  elif filename.endswith(('.pdf', '.docx', '.txt', '.xlsx')):
    return "Documents"
  elif filename.endswith(('.mp4', '.mkv')):
    return "Videos"
  else:
    return "Others"

# -------- CREATE FOLDER --------
def create_folder(base_path, folder_name, dry_run=False):
  folder_path = os.path.join(base_path, folder_name)
  if not os.path.exists(folder_path):
    if dry_run:
      print(f"[DRY RUN] Would create folder: {folder_path}")
    else:
      os.makedirs(folder_path)
  return folder_path

# -------- FILE HASH (FOR DUPLICATES) --------
def get_file_hash(file_path):
  hash_md5 = hashlib.md5()
  with open(file_path, 'rb') as f:
    for chunk in iter(lambda: f.read(4096), b""):
      hash_md5.update(chunk)
  return hash_md5.hexdigest()

# -------- LOGGING --------
def log_action(message):
  log_file = "log.txt"
  with open(log_file, "a", encoding="utf-8") as f:
    f.write(message + " "+ datetime.now().strftime("%Y-%m-%d %H:%M:%S")+ "\n")
    f.flush()

# -------- MAIN ORGANIZER FUNCTION --------
def organize_files(path, dry_run=False):
  if dry_run:
    print("Running in DRY RUN mode — no files will be moved or deleted\n")
    
  files = os.listdir(path)
  hash_map = {}

  for file in files:
    file_path = os.path.join(path, file)

    if os.path.isfile(file_path):
      # ---- DUPLICATE CHECK ----
      file_hash = get_file_hash(file_path)
      if file_hash in hash_map:
        if dry_run:
          print(f"[DRY RUN] Would move duplicate: {file} into DuplicateFile")
        else:
          duplicateFolder = os.path.join(path, "DuplicateFile")
          os.makedirs(duplicateFolder, exist_ok=True)  # safe, creates if missing

          dest_path = os.path.join(duplicateFolder, file)

          # Handle filename collisions
          base, ext = os.path.splitext(file)
          counter = 1
          while os.path.exists(dest_path):
            dest_path = os.path.join(duplicateFolder, f"{base}_{counter}{ext}")
            counter += 1

          shutil.move(file_path, dest_path)
          log_action(f"Duplicate file moved to DuplicateFile: {file}")
          # os.remove(file_path)
          # log_action(f"Deleted duplicate: {file}")
        continue
      else:
        hash_map[file_hash] = file

            # ---- SORTING ----
      category = get_category(file)
      folder_path = create_folder(path, category, dry_run=dry_run)
      dest_path = os.path.join(folder_path, file)

      # Handle filename collision
      if not dry_run:
        counter = 1
        base, ext = os.path.splitext(file)
        while os.path.exists(dest_path):
          dest_path = os.path.join(folder_path, f"{base}_{counter}{ext}")
          counter += 1

      if dry_run:
        print(f"[DRY RUN] Would move: {file} → {category}")
      else:
        shutil.move(file_path, dest_path)
        log_action(f"Moved {file} → {category}")

# -------- CLI --------
def main():
  parser = argparse.ArgumentParser(description="File Organizer Tool")
  parser.add_argument("--path", required=True, help="Folder path to organize")
  parser.add_argument("--dry-run", action="store_true", help="Preview changes without modifying files")

  args = parser.parse_args()
  organize_files(args.path, args.dry_run)

if __name__ == "__main__":
  main()