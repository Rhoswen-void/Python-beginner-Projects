#Writing a text file

file_path = "Documentation/Infos/test.txt"

try:
    with open(file_path,"r") as f:
        content = f.readlines()
        print(content)
except FileNotFoundError:
    print("That file was not found..")
except PermissionError:
    print("You do not have permission to read that file")
