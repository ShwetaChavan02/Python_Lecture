# 18/12/26
# regular expression

text="""
My name is Shweta
My email is shwetachavan0204@gmail.com
Contact me at 8265021511
My alternative contact number is 1234567890
"""

text="Call me at 1234567890 or 0987654321"
numbers=[]
for word in text.split():
    if word.isdigit():
        numbers.append(word)
print(numbers)

# defination
# a regular expression is a sequence of characters that defines a search pattern
# it is used to indentify and extract specific patterns from strings

import re
text="My contact number is 1234567890"
result=re.findall(r'\d+',text) # d+ used to print one or more digits
print(result)

# metacharacters and its usage
# basic character matching
import re
text="Python is powerfull"
print(re.findall("Python",text))
print(re.findall("power",text))

# understanding repetition opeartor
text="a aa aaa aaaa b ab abb"
print(re.findall(r'a*',text))  # matches 0 or more occurence, removes b and ab and abb
print(re.findall(r'a+',text))  # matches 1 or more occurence, removes b and ab and abb
print(re.findall(r'a?',text))  # matches 0 or 1 occurence, removes b and ab and abb

# character classes
text="Py1Thon123 Java456 C++"
print(re.findall(r'[A-Z]',text))
print(re.findall(r'[0-9]',text))
print(re.findall(r'[A-Za-z]+',text))

# grouping and alteration
text="I like Python and Java"
pattern1=r"Java|Python"
#pattern=r"Python|Java"
print(re.findall(pattern1,text))

# grouping example
text="2025-12-16"
pattern=r"(\d{4})-(\d{2})-(\d{2})"
result=re.search(pattern,text)
if result:
    print(result.group(0)) # whole date 
    print(result.group(1)) # 1st group of digits
    print(result.group(2)) # 2nd group of digits
    print(result.group(3)) # 3rd group of digits

    # common patterns and techniques
# technique 1 : word boundaries
# only matches the complete word , not category or scatter
text = "cat category scatter cat"
print(re.findall(r'\bcat\b',text))

# technique 2 :  greedy and non greedy matching
text="<p>Hello</p><p>World</p>"
print(re.findall(r'<*>',text)) # only identifies the first p content in greedy way
print(re.findall(r'<.*>',text)) # identifies the p content in greedy way
print(re.findall(r'<.*?>',text)) # identifies the p content in non greedy way

# technique 3 : case insensitive matching
text="Python PYTHON python"
print(re.findall(r'python',text))  # PRINTS ONLY THE MATCHING TEXT
# print(re.findall(r'python',text,re.IGNORECASE)) # PRINTS EVERYTHING

import re
text="Python is easy.Python is powerfull."
# search
print(re.search(r'Python',text))
# find all
print(re.findall(r'Python',text))
# replace
print(re.sub(r'Python','Java',text))
# split
print(re.split(r'\s+',text))

# we want to extract only 100 and 300
# positive lookahead (?=...)
# checks whether a particular pattern exists after the current
import re
text="100 USD, 200 INR, 300 USD, 400 INR"
pattern=r"\d+(?= USD)"
print(re.findall(pattern, text))
pattern1=r"\d+(?= INR)"
print(re.findall(pattern1, text))

# negative lookahead (?!...)
# checks that a particular pattern does not follow the current
text="100 USD, 200 INR, 300 USD, 400 INR"
pattern=r"\d+(?! USD)"
print(re.findall(pattern, text))
pattern1=r"\d+(?! INR)"
print(re.findall(pattern1, text))

pattern=r"\b\d+\b(?! USD)"
print(re.findall(pattern,text))

# positive lookbehind
# extract numbers that are preceded by $
text="Price is 100$, $300 and $250"
pattern=r"(?<=\$)\d+"
print(re.findall(pattern,text))

# negative lookbehind
# extract numbers that not are preceded by $
text="Price is 100$, $300 and $250"
pattern=r"(?<!\$)\b\d+\b"
print(re.findall(pattern,text))

# building regular expression pattern
# to check if contact number is valid or not
# should start with 6, 7, 8, 9 or +91 and should be 10 digits
import re
text="""
Contact : 9123456789
Contact :+91 8265021511
Contact : 9876543210
"""
pattern=r"\b(?:\+91[\s-]?)?[6-9]\d{9}\b"
print(re.findall(pattern,text))

# extarcting date 
text="""
Meeting date: 16-12-2026
Joining date: 01/01/2025
Birth date: 25.08.2000
"""
# build the pattern
pattern=r"\b\d{2}[-/]\d{2}[-/]\d{4}\b"
dates=re.findall(pattern,text)
print(dates)

# extracting time
text="""
Class starts at 09:30 AM.
Meeting is at 14:45.
Lunch is at 01:15 PM.
"""
pattern=r""