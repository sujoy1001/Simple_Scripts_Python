import os
import shutil

file_path = input("Enter Absolute File Path : ")
os.chdir(file_path)

for file in os.listdir():
    if os.path.isfile(file):
        file_extension = os.path.splitext(file)[1].lstrip('.')
        if os.path.exists(file_extension):
            print("Directory Found")
        else:
            os.mkdir(file_extension)
            print(f"Folder with extension {file_extension} created")
        shutil.move(file, file_extension)
        print(f"{file} moved")
        
