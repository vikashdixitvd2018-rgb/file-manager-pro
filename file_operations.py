# file_operations.py - FIXED VERSION
from pathlib import Path
import os

def createfile():
    try:
        name = input("please enter a file name :-")
        path = Path(name)
        if not path.exists():
            with open(path, "w") as fs:
                data = input("what you want to write :-")
                fs.write(data)   
                print("file creating sucessfully")
        else:
            print("error file name already exists")
    except Exception as err:
        print(f"an error occured as {err}")

def readfile():
    try:
        name = input("please tell your file name :-")
        path = Path(name)
        if path.exists():
            with open(path, "r") as fs:
                content = fs.read()
                print(f"your file content is {content}")
        else:
            print("error such file not exist")
    except Exception as err:
        print(f"an error occured as {err}")

def updatefile():
    try:
        name = input("enter your file name :-")
        path = Path(name)
        if path.exists():
            print("operations")
            print("press 1 for renaming the file")
            print("press 2 for appending to the file")
            print("press 3 for overwriting the file")

            choice = int(input("tell your choice :-"))
            if choice == 1: 
                newname = input("enter your new file name :-")
                newpath = Path(newname)
                if not newpath.exists():
                    path.rename(newpath)
                    print("file renamed successfully")
                else:
                    print("error file name already exists")
            elif choice == 2:
                with open(path, "a") as fs:
                    data = input("what you want to append :-")
                    fs.write("\n" + data)
                    print("file updated successfully")
            elif choice == 3:
                with open(path, "w") as fs:
                    data = input("what you want to overwrite :-")
                    fs.write(data)
                    print("file overwritten successfully")
    except Exception as err:
        print(f"an error occured as {err}")

def deletefile():
    try:
        name = input("please enter your file name :-")
        path = Path(name)
        if path.exists():
            path.unlink()
            print("file deleted successfully")
        else:
            print("error such file not exist")
    except Exception as err:
        print(f"an error occured as {err}")

# ============================================
# IMPORTANT: This menu only runs when you run
# the file directly, NOT when imported
# ============================================
if __name__ == "__main__":
    print("press 1 for creating a file ")
    print("press 2 for reading a file ")
    print("press 3 for updating a file ")
    print("press 4 for deleting a file ")

    try:
        a = int(input("\ntell your response :-"))
        if a == 1:
            createfile()
        elif a == 2:
            readfile()
        elif a == 3:
            updatefile()
        elif a == 4:
            deletefile()
        else:
            print("Invalid choice")
    except ValueError:
        print("Please enter a number")