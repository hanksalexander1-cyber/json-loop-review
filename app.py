import json
from tabulate import tabulate


file = "thejsonfile.json"
with open(file, "r") as file:
    data = json.load(file)
    
price = 0
empty_list1 = []    
empty_list2 = []
for section in data:
    for i in data[f"{section}"]:
        if section == "products":
            empty_list1.append((i["name"], i["price"], i["costToProduce"]))
        if section == "customers":
            empty_list2.append((i["name"], i["processingFee"], i["orders"] ))

print(empty_list2)

current_index = 0
ind = 0
while True:
    print(f"customer is: {empty_list2[current_index][0]}")
    for item in empty_list2[ind][3]:
        print(item)


for item in i[f"orders"]:
    if item > 0:
        price += empty_list1[ind][2]

print(f"{price:.2f}")       