#Writing a json file

import json

employee = {
    "name": "Spongebob",
    "age": 30,
    "job": "cook"
}

file_path = "Documentation\\Infos\\output.json"

try:
    with open(file_path,"w") as f:
        json.dump(employee, f, indent=4)
        print(f"json file {file_path} was created")
except FileExistsError:
    print("The file already exists.")
    