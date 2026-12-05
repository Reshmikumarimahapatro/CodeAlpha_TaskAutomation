
import os
import shutil

print("Welcome to JPG File Organizer!")

source_folder = input("Enter the folder path containing JPG files: ")

destination_folder = input("Enter the destination folder path: ")

if not os.path.exists(source_folder):
    print("Source folder does not exist!")

else:
    os.makedirs(destination_folder, exist_ok=True)

    moved_files = 0

    for file_name in os.listdir(source_folder):

        if file_name.lower().endswith((".jpg", ".jpeg")):

            source_path = os.path.join(source_folder, file_name)

            destination_path = os.path.join(destination_folder, file_name)

            shutil.move(source_path, destination_path)

            print("Moved:", file_name)

            moved_files += 1

    print("\n----- Organization Summary -----")
    print("Total JPG files moved:", moved_files)

    print("Files organized successfully!")

print("Thank you for using JPG File Organizer!")
