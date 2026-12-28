# with open('miracle-in-the-andes.txt', 'rb') as file:
#     book = file.read()

# print(book[4560:4580])

# print(book[4560:4580].hex(' '))

import re # regular expressions

with open('miracle-in-the-andes.txt', encoding='utf-8') as file:
    book = file.read()

# print(book)

# How many chapters are there in the book?

# a) With string methods
chapter_count = book.count('Chapter')
#print(chapter_count)


# b) With regex methods
pattern = re.compile('Chapter [0-9]+')
findings = re.findall(pattern, book)
print(findings)
print(len(findings))


# Which are the sentences where 'love' was used?
pattern = re.compile('[A-Z]{1}[^.]*[^a-zA-Z]+love[^a-zA-Z]+[^.]*.')
findings = re.findall(pattern, book)
print(findings)
print(len(findings))

# print(book.split())

pattern = re.compile('[a-zA-Z]+')
findings = re.findall(pattern, book.lower())
print(findings)
print(len(findings))

d = {}
for word in findings:
    if word in d.keys():
        d[word] = d[word] + 1
    else:
        d[word] = 1
        
# print(d)

d_list = []
for (key, value) in d.items():
    d_list.append((value, key)) # because in a list who entries are multi-value, it uses the leftmost value
    
print(sorted(d_list, reverse=True))

print('')

# extract the paragraphs where 'love' was used
pattern = re.compile('[^\n]+love[^\n]+')
findings = re.findall(pattern, book)
print(findings[:2])

print('')


# extract the chapter titles
# method 1:
pattern = re.compile('[a-zA-Z ,]+\n\n')
findings = re.findall(pattern, book)
findings = [item.strip('\n\n') for item in findings]
print(findings)

# method 2:
pattern = re.compile('([a-zA-Z ]+)\n\n')
findings = re.findall(pattern, book)
print(findings)



# function that finds the number of occurrances of any word
def find(w):
    pattern = re.compile('[a-zA-Z]+')
    findings = re.findall(pattern, book.lower())
    d = {}
    for word in findings:
        if word in d.keys():
            d[word] = d[word] + 1
        else:
            d[word] = 1
    try:
        return d[w]
    except:
        return f'The book does not contain the word: {w}'
    
print(find('love'))
print(find('hate'))