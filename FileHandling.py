from pathlib import Path
import os
def fileReadInExplorer():
        path=Path("")
        fileList= list(path.rglob("*"))
        for index, filePath in enumerate(fileList):
                print(f"{index+1}: {filePath}")
             

def readFile():
        try:
                fileReadInExplorer()
                fileName=input("Enter the file name you want to read: ")
                file=Path(fileName)
                if not file.exists() and not file.is_file():
                        return "Sorry this file does not exist"
                with open(file,"r") as fs:
                        print(fs.read())
        except Exception as err:
                print(f"Not able to read the file: {err}")

def createFile():
        try:
                fileReadInExplorer()
                fileName=input("Give a name to Your File: ")
                file=Path(fileName)
                if file.exists():
                        print("Sorry this file aleady exist")
                        return
                with open(file,"w") as fs:
                        content=input("Write the content for your created file: ")
                        fs.write(content)
        except Exception as err:
                print(f"Not able to write the file: {err}")     

def updateFile():
        try:
                fileReadInExplorer()
                fileName=input("Which file you want to update(Specify its path)")
                file=Path(fileName)
                if not file.exists() and not file.is_file():
                        print("Sorry this file doest not exist")
                        return
                print("Enter 1 for changing the file name")
                print("Enter 2 for overwrite the content of the file")
                print("Enter 3 for adding the new content in the file")
                check=int(input("Enter the choice:"))
                if check==1:
                       newPath= input("Enter the new path: ")
                       file.rename(newPath)
                elif check==2:
                        newContent=input("Enter the new content for the file: ")
                        with open(file,"w") as fs:
                                fs.write(newContent) 
                elif check==3:
                        addContent=input("Enter the content you want to add in the file: ")
                        with open(file,"a") as fs:
                                fs.write(addContent)
                print("File Updated")                
        except Exception as err:
                print(f"Unable to update the file {err}")



def deleteFile():
        try:
               fileReadInExplorer()
               fileName= input("Enter the name of the file you want to delete: ")
               file=Path(fileName)
               if file.exists() and file.is_file():
                       os.remove(file)
        except Exception as err:
                print(f"Unable to delete the file {err}")      

                
                                 
print("Enter 1 for Reading a file: ")
print("Enter 2 for Creating a file: ")
print("Enter 3 for Updating a file: ")
print("Enter 4 for Deleting a file: ")

check =int(input("Enter the option: "))
if check==1:
        readFile()
elif check==2:
        createFile()
elif check==3: 
        updateFile()
elif check==4: 
        deleteFile()          