#Program to write csv files
import csv

employees = [["Name","Age","Job"],
             ["Spongebob",30,"Cook"],
             ["Patrick",37,"Unemployed"],
             ["Sandy",27,"Scientist"]
             ]

file_path = "Documentation\\Infos\\output.csv"

with open(file_path,"w",newline="") as f:
    writer = csv.writer(f)

    print(f"A file {file_path} was created.")
    for row in employees:
        writer.writerow(row)

    print(f"New data has been added to {file_path}")

