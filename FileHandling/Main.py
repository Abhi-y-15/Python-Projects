from pathlib import Path #for the path
import os 

def readFileNFolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i,items in enumerate(items):
        print(f"{i}:{items}")


print("Press 1 for creating the file.")
print("Press 2 for reading the file.")
print("Press 3 for updating the file.")
print("Press 4 for deleting the file.")



def createFile():
    try:
        readFileNFolder()
        name = input("Please tell your file name : ")
        p = Path(name)
        if not p.exists():
            with open(f"{p}","w") as f:
                data = input("What do you want to enter : ")
                f.write(data)

        else:
            with open(f"{p}","a") as f:
                data = input("What do you want to enter : ")
                f.write(data)
                print("FILE CREATED SUCCESSFULLY")

    except Exception as err:
        print(f"An error occured as {err}")




def readFile():

    try:

        readFileNFolder()
        name = input("Please tell your file name : ")
        p = Path(name)
        if p.exists():
            with open (f"{p}","r") as f:
                data = f.read()
                print(data)
            print("File read successsfully")
        else:
            print(f"FILE DOES NOT EXIST")
    except Exception as err:
        print(f"An error occured as {err}")



def option ():
    try :
        print("Press 1 for overwrite the file.")
        print("Press 2 for append the file.")
        print("Press 3 for change the filename.")
    except Exception as err:
        print(f"An error occured as {err}")
        


def updateFile():

    try:
        readFileNFolder()
        name = input("Please tell your file name : ")
        p = Path(name)
        if p.exists() and p.is_file():
            option()
            choice = int(input("Enter the choice : "))
            if choice == 1:
                with open (f"{p}","w") as f:
                    data = input("Enter the data you want to write : ")
                    f.write(data)    
            elif choice == 2:
                with open (f"{p}","a") as f:
                    data = input("Enter the data you want to write : ")
                    f.write(" " + data) 
            elif choice == 3 :
                x = input("Enter the updated file name.")
                p2 = Path(x)
                p.rename(p2)
            else:
                print("Enter the correct number") 
        else:
                print(f"FILE DOES NOT EXIST")  

    except Exception as err:
        print(f"An error occured as {err}")


def deleteFile():
    try:
        readFileNFolder()
        name = input("Enter the name of the file : ")
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(p)
            print("File removed successfully")
        else:
            print("No such file exist")
        
    except Exception as err:
        print(f"An error occured as {err}")



x = int(input("Enter your reponse : "))
try:
    if x == 1:
        createFile()
    elif x == 2:
        readFile()

    elif x == 3:
        updateFile()

    elif x == 4:
        deleteFile()
    else:
        raise ValueError("Please Enter valid number")
except Exception as err:
    print("The file is not updated due to {err}")

