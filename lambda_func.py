words = ["apple", "hi", "banana", "cat"]

# Sort by word length (shortest -> longest)
sorted(words, key=lambda w: len(w))
# -> ['hi', 'cat', 'apple', 'banana']

# Reverse it (longest -> shortest)
sorted(words, key=lambda w: len(w), reverse=True)
# -> ['banana', 'apple', 'cat', 'hi']

#______________________________________________________________

students = [("Riya", 85), ("Amit", 92), ("Zoya", 85), ("Karan", 70)]

# Return a tuple inside lambda: (-score, name)
# Putting a minus sign in front of a number flips it to descending!
sorted(students, key=lambda s: (-s[1], s[0]))

#_____________________________________________________________

nums = [1, 2, 3, 4, 5]

# Loop way:
doubled = []
for x in nums:
    doubled.append(x * 2)

# map() way:
doubled = list(map(lambda x: x * 2, nums))
# -> [2, 4, 6, 8, 10]
#map() does NOT return a list directly — wrap it in list(...) if you want to print, index, or check len()

#______________________________________________________________

#filter() : Keep Only Items Where Condition is True
evens = list(filter(lambda x: x % 2 == 0, nums))
# -> [2, 4]

#______________________________________________________________

#replacement of maps and filter
doubled = [x * 2 for x in nums]                 # same as map
evens   = [x for x in nums if x % 2 == 0]       # same as filter
big_sq  = [x**2 for x in nums if x > 2]         # both together! -> [9, 16, 25]





