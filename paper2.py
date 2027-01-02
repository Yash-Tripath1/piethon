def extract_border_elements(arr):
    if len(arr)==0:
        return []
    elif len(arr)==1:
        return arr
    else:
        return [arr[0], arr[-1]]
#______________________________________________

#Dictionary – Add Average Key with Absolute Difference Value
def add_average_key_diff(d, k1, k2):
    avgkey = round((k1 + k2) / 2)

    absvalue = abs(d[k1] - d[k2])

    d[avgkey] = absvalue
#_______________________________________________

'''
Read a list of integers and a divisor k. Create a dictionary in which:
- Keys are the remainders.
- Values are lists of numbers having that remainder.
- Sort the dictionary keys and each value list.
- Print them in the:
0 - 3,6
1 - 1,4
2 - 2,5
'''
s = input()
k = int(input())

l = list(map(int, s.split(",")))

d = {}

for n in l:
    r = n % k

    if r not in d:
        d[r] = []

    d[r].append(n)

for key in sorted(d):
    values = sorted(d[key])

    print(f"{key} - {','.join(map(str, values))}")
    #______________________________________________
'''
data = [
    {"book_id": "B1", "pages": 200, "rating": 4.5},
    {"book_id": "B2", "pages": 300, "rating": 3.5},
    {"book_id": "B3", "pages": 150, "rating": 5.0}
]
'''
def book_analysis(data, request):

    if request == "average_rating":
        return round(sum(b["rating"] for b in data) / len(data), 2)

    elif request == "average_pages":
        return round(sum(b["pages"] for b in data) / len(data), 2)

    elif request == "longest_book":
        return max(data, key=lambda b: (b["pages"], b["rating"]))["book_id"]

    elif request == "above_average_books":

        avg_rating = sum(map(lambda b: b["rating"], data)) / len(data)
        avg_pages = sum(map(lambda b: b["pages"], data)) / len(data)

        result = set(map(
            lambda b: b["book_id"],
            filter(lambda b: b["rating"] > avg_rating and b["pages"] > avg_pages, data)
        ))

        return result