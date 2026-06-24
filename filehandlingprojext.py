# basic crud operations in python 
# we have to make changes in our current folder not our whole system so we will acccess the file of tthis folder only 

from pathlib import Path
import os 

def readfileandfolder():
    path=Path('')
    items= list(path.rglob('*'))
    for i, items in enumerate(items):
        print(f"{i+1} {items}")
        # it gives all file and folder in our folder 


# gives the path of our current folder 

# recursive read and give all the items in our folder 
# for storing index and values in a list differently we can use enumerate funnction 



def createFile():
    try: # using exception handling 
        readfileandfolder()
        name=input(" please tell your file name ")
        # now ask file name 
        p=Path(name ) # name of file 
        if not p.exists() :
            # if file already exits 
            # open file with append or write mode to give him a choice to write something 
            with open(p,'w') as fs:
                data =input("what you want to write inthis file ")
                fs.write(data)
            print("file created sucessfully ")
        else:
            print("this file already exists ")

        

        
    except Exception as err:
        print(f"an error occurd as {err}")


    
def readFile():
    try:
        readfileandfolder()
        name=input("which file you want to read ")
        p=Path(name)
        if p.exists() and p.is_file():
            with open(p,'r') as fs:
                data= fs.read()
                print(data)
            print("readed sucessfully")
        else:
            print("the file doesnt exist ")
    except Exception as err:
        print(f"an error occurred as as {err}")
        
            
def updateFile():
    try:
        readfileandfolder()
        name=input("tell which file you want to update ")
        p=Path(name)
        if p.exists() and p.is_file():
            print(" press 1 for changing the name of your file ")
            print("press 2 for overwriting the data of your file")
            print("press 3 for apppending some content of your file ")

            res=int(input("tell your response "))
            
            if res==1:
                name2=input("tell your new file name ")
                p2=Path(name2)
                p.rename(p2)

            if res==2:
                with open(p,'w') as fs:
                    data=input("tell me what you want to write this over write your data  ")
                    fs.write(data)
            if res==3:
                with open(p,'a') as fs:
                    data=input("tell me what you want to write it will add your data at last   ")
                    fs.write(data)

    except Exception as err:
        print("an error occured as {err}")

def deleteFile():
    try:

        readfileandfolder()
        name=input("which file you want to delete")
        p=Path(name)
        if p.exists() and p.is_file():
            os.remove(p) # to remove a path 

            print("file removed sucessfully ")
        else:
            print("no such file exists ")
    except Exception as err:
        print(f"an error occured as {err}")


    









print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for updating a file")
print("Press 4 for deletion a file")


check=int(input("tell your choice "))

if check==1:
    createFile()

if check==2:
    readFile()

if check==3:
    updateFile()

if check==4:
    deleteFile()