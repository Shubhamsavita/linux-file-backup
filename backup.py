import os
import shutil

SOURCE_FOLDER = "source_files"
BACKUP_FOLDER = "backup_files"

print("Files to backup:\n")

files = os.listdir(SOURCE_FOLDER)

count = 0

for file in files:
	count += 1

	print("Copying :", file)

	source_path = os.path.join(SOURCE_FOLDER,file)
	
	backup_path = os.path.join(BACKUP_FOLDER,file)

	shutil.copy2(source_path, backup_path)


print("\n================================")

print("Backup completed Successfully!")

print("=================================")

print("\nTotal files backed up:", count)

