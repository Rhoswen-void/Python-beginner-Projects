#Program to read json
import json

file_path = "Documentation\\Infos\\output.json"

with open(file_path, "r")as f:
    content = json.load(f)

    print(content)