#IMPORTANT IMPORTANT STARRRR STAR


data = [
    {
        "customer": "Yash",
        "orders": [{"qty": 2}, {"qty": 5}]
    },
    {
        "customer": "Anu",
        "orders": [{"qty": 3}]
    }
]

print(data[0]["orders"][0]["qty"])  #2


quantities = []

for customer in data:
    for order in customer["orders"]:
        quantities.append(order["qty"])
print(quantities)


#taking inputs until stopped
while True:
    s = input()

    if s == "stop":
        break

    if s == "":
        continue