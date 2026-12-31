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





