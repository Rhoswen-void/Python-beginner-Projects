#Writing files

txt_data = ["Eugene","Spongebob","Squidward","Patrick"]
file_path = "Documentation\\Infos\\test.txt"

try:
 with open(file_path, "w") as file:
    for employee in txt_data:
      file.write(employee + "\n")
    print(f"Text file {file_path} was created")
except FileExistsError:
  print("This file already exists.")