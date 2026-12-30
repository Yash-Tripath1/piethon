def is_dot_com_or_dot_in(s: str):
    return s.endswith(".com") or s.endswith(".in")

def is_present_in_opposite_halves(elem, l1: list, l2: list):
    return ((elem in l1[0:(len(l1)//2)] and elem in l2[(len(l2)//2):]) or
               elem in l2[0:(len(l1)//2)] and elem in l1[(len(l2)//2):])

#print(is_present_in_opposite_halves(3, [1,3,2,4], [5,6,3,8]))

def count_odd_digit_nums(nums: list):
    count=0
    for i in nums:
        if i is not None and i%2!=0 and len((str(abs(i))))==3:
            count+=1
    return count

#print(count_odd_digit_nums([101, -203, 121, None, 300]))

#___________________________________________________________________________

n=int(input())
l=[]
for i in range(n):
    parts=input().split()
    initials=[p[0] + "." for p in parts[:-1]]
    initials.append(parts[-1])
    l.append(" ".join(initials))  #space required
l.sort()

for name in l:
    print(name)

#____________________________________________________________________________

'''grocery_list = [
{"name": "Apples", "price": 2.5, "quantity": 4},     # total = 10.0
{"name": "Milk", "price": 3.0, "quantity": 2},       # total = 6.0
{"name": "Bread", "price": 2.0, "quantity": 5},      # total = 10.0
{"name": "Eggs", "price": 0.5, "quantity": 12},      # total = 6.0
]

Total bill amount:
process_grocery_list(grocery_list, "total_bill_amount")
Output: 32.0

Item with maximum quantity:
process_grocery_list(grocery_list, "max_quantity_item")
Output: "Eggs"

Sort by total amount (DESCENDING), then by name (ascending):
process_grocery_list(grocery_list, "sort_by_total_amount")
Output:
[
{"name": "Apples", "price": 2.5, "quantity": 4},
{"name": "Bread", "price": 2.0, "quantity": 5},
{"name": "Eggs", "price": 0.5, "quantity": 12},
{"name": "Milk", "price": 3.0, "quantity": 2},
]'''

def process_grocery_list(grocery_list: list, task: str):
    if task == "total_bill_amount":
        return sum(item["price"]*item["quantity"] for item in grocery_list)
    if task== "max_quantity_item":
        return max(grocery_list, key=lambda item: item["quantity"])["name"]
    if task =="sort_by_total_amount":
        return sorted(
            grocery_list, 
            key=lambda item: (-item["price"]*item["quantity"], item["name"]) #descending
        )

#___________________________________________________________________________
import sys
text=sys.stdin.read()   
vowels=set("aeiou")
count=0
result=[]
for ch in text:
    if ch in vowels:
        count+=1
        # ub before odd numbered vowels, dub before even ones
        result.append("ub" if count%2==1 else "dub")
    result.append(ch)
sys.stdout.write("".join(result))


