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

pattern = re.compile('Chapter [0-9]+')
findings = re.findall(pattern, book)
print(findings)
print(len(findings))