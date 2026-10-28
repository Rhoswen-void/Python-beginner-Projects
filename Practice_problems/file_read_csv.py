#Program to read a csv file

import csv

file_path = "Documentation\\Infos\\output.csv"

with open(file_path,"r")as f:
    content = csv.reader(f)
    #print(content) It only prints the memory location of that content

    for line in content:
        print(line)
    