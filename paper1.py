# 1) Extract Middle Elements from a List
def extract_middle_elements(lst):
    if len(lst)%2==0:
        return  [lst[len(lst)//2 -1], lst[len(lst)//2]]
    else:
        return [lst[len(lst)//2]]

#print(extract_middle_elements([3, 6, 9, 12, 15, 18]))
#______________________________________________________________

# 2) rearranges the three words of the sentence according to the 0-based index tuple order.
def shuffle_sentence(sentence: str, order: tuple):
    words=sentence.split()
    result=[]
    for i in order:
        result.append(words[i])
    return " ".join(result)
#print(shuffle_sentence("apple banana orange", (0, 2, 1)))

#Shortcut
#return " ".join(sentence.split()[i] for i in order)
#________________________________________________________________

# 3)  True if both numbers are strictly positive, both strictly negative, or both zero. Otherwise False.
def same_sign(a,b):
    return (a>0 and b>0)or (a<0 and b<0) or (a==0 and b==0)

#print(same_sign(a=0, b=-20))
#_________________________________________________________________

# 4)  returns True if the string is a palindrome ignoring spaces, punctuation, and capitalisation.

def is_palindrome(s):
    words=s.split()
    result=[]
    for i in words:
        i = i.lower()
        i = i.strip(". , !")
        i=i.strip(" ")
        result.append(i)
    m="".join(result)
    return m==m[::-1]

print(is_palindrome("No lemon, no melon"))
#but this doesnt work if punctuation is in between like I'm

'''
cleaned = ""
    for c in s:                 # go char-by-char, not word-by-word
        if c.isalnum():         # keeps letters+digits, kills ALL punctuation
            cleaned += c.lower()
    return cleaned == cleaned[::-1]
'''
#__________________________________________________________________

'''
Read n, then n full names. Convert each to "Last, F.M." format and print all names sorted alphabetically.
Initials = first letter of every name part EXCEPT the last, each followed by a dot, joined with NO spaces.
'''
n=int(input())
result=[]
for _ in range(n):
    names=input().split()
    first=names[-1]
    for p in names:
        initials = [p[0] + "." for p in names[:-1]]
    result.append(first + ", " + initials)

result.sort()
for name in result:
    print(name)
#________________________________________________________________

'''
employee_list = [
    {"employee_id": 1, "tasks_completed": 30, "hours_worked": 40},
    {"employee_id": 2, "tasks_completed": 60, "hours_worked": 90},
    {"employee_id": 3, "tasks_completed": 60, "hours_worked": 100},
    {"employee_id": 4, "tasks_completed": 50, "hours_worked": 100},
    {"employee_id": 5, "tasks_completed": 10, "hours_worked": 30},
]

"total_tasks_completed"	Sum of all tasks
"most_efficient_employee"	employee_id of highest efficiency = tasks / hours; tie → higher tasks_completed wins
"sort_by_hours_worked"	List of employee_ids sorted by hours descending; tie → tasks descending
"productive_team_members"	IDs with tasks_completed >= 20, original order preserved
'''
def process_employees(employee_list, request):
    if request=="total_tasks_completed":
        return sum(item["tasks_completed"]  for item in process_employees)
    
    if request=="most_efficient_employee":
        best=max(employee_list, key = lambda item: 
                 (item["tasks_completed"]/item["hours_worked"], item["tasks_completed"]))
        return best["employee_id"]
    
    if request == "sort_by_hours_worked":
        ranked=sorted(employee_list, key = lambda item: 
                      (-item["hours_worked"], -item["tasks_completed"]))
        return [item["employee_id"] for item in ranked]

    if request == "productive_team_members":
        return [e["employee_id"] for e in employee_list if e["tasks_completed"] >= 20]


    




